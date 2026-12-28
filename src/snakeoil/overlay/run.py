# SPDX-License-Identifier: MPL-2.0
"""Run a model statement by statement and note what each statement defines.

A statement is "kept" if the plain model can hold it as it is written, else it is
"building" code, and the plain model holds what it built in its place.
"""

import ast
import builtins
import functools
import gc
import importlib.abc
import importlib.machinery
import importlib.util
import inspect
import itertools
import sys
import traceback
from collections.abc import Callable, Generator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path
from types import CodeType, FrameType, FunctionType, ModuleType

import snakeoil
from snakeoil import vocabulary
from snakeoil.constants import LANGUAGE, OTHER_MODULES, SUFFIX
from snakeoil.file_limits import WrongLimits, read_limits
from snakeoil.overlay.constants import (
    CLASS_FORMS,
    LANGUAGE_CALLS,
    NO_DECORATOR,
    NO_FUNCTION,
    NO_INNER_CLASS,
    NO_TOOL,
    TOOL_NAME,
    TOOL_NUMBERS,
    UNSEEN_CALLS,
)
from snakeoil.overlay.problems import DefinitionError, ModelCodeError, OverlayError
from snakeoil.overlay.rules import Rule, read_rule
from snakeoil.support.constants import PURE

_RUNS = itertools.count()

_MODEL_BASES = (
    vocabulary.Part,
    vocabulary.Attribute,
    vocabulary.PortDef,
    vocabulary.Action,
    vocabulary.StateMachine,
    vocabulary.State,
    vocabulary.Requirement,
    vocabulary.Derivation,
    int,
    float,
    str,
)

_USAGES = (
    vocabulary.Part,
    vocabulary.Interface,
    vocabulary.Flow,
    vocabulary.Requirement,
    vocabulary.Derivation,
)


_Definition = ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef


class _TooDeep(RecursionError):
    """A rule that is too deep to be read, not a failure of the model's code."""


@dataclass
class Step:
    """One top-level statement after it ran."""

    node: ast.stmt
    kept: bool
    classes: list[type] = field(default_factory=list)  # the definitions it made


@dataclass
class Run:
    """A model that has run."""

    path: Path
    source: str
    tree: ast.Module
    namespace: dict[str, object]
    steps: list[Step] = field(default_factory=list)
    trees: dict[str, ast.Module] = field(default_factory=dict)
    rules: dict[type, Rule] = field(default_factory=dict)
    limits_lines: list[int] = field(default_factory=list)  # of calls of `limits` ran
    # what `requirement(...)` met that may have no place in the plain model
    functions: list[tuple[int, str]] = field(default_factory=list)  # line, name
    inner: dict[type, int] = field(default_factory=dict)  # class in a class -> line
    requirements: list[type] = field(default_factory=list)  # all that are marked
    derived: dict[type, int] = field(default_factory=dict)  # from one of them -> line


@contextmanager
def _watching_limits(run: Run) -> Generator[None]:
    """Note the line where code of the model calls `snakeoil.limits`.

    The function itself is watched, so a call counts however it is reached.
    """
    watch = sys.monitoring
    tool = next((n for n in TOOL_NUMBERS if watch.get_tool(n) is None), None)
    if tool is None:
        raise DefinitionError(str(run.path), 1, NO_TOOL)
    started, code = watch.events.PY_START, vocabulary.limits.__code__

    def note(*_: object) -> None:
        caller = sys._getframe(1).f_back  # above this function and `limits`
        if caller and caller.f_code.co_filename == str(run.path):
            run.limits_lines.append(caller.f_lineno)

    watch.use_tool_id(tool, TOOL_NAME)
    watch.register_callback(tool, started, note)
    watch.set_local_events(tool, code, started)
    try:
        yield
    finally:
        watch.set_local_events(tool, code, watch.events.NO_EVENTS)
        watch.register_callback(tool, started, None)
        watch.free_tool_id(tool)


@contextmanager
def _reading_rules(run: Run) -> Generator[None]:
    """`requirement(...)` reads the rule at once: with the values of that moment, and
    with the code of the model still on the stack."""
    original = vocabulary.requirement

    def requirement(*, id: str) -> Callable[[type], type]:
        mark = original(id=id)

        def decorate[C: Callable[..., object]](cls: C) -> C:
            mark(cls)
            _declared(run, cls, sys._getframe(1))
            return cls

        return decorate

    places = [(vocabulary, "requirement"), (snakeoil, "requirement")]
    for module, name in places:
        setattr(module, name, requirement)
    try:
        yield
    finally:
        for module, name in places:
            setattr(module, name, original)


def _decorated(run: Run, frame: FrameType) -> _Definition | None:
    """The definition of the model file whose decorator the frame applies."""
    if frame.f_code.co_filename != str(run.path):
        return None
    for node in ast.walk(run.tree):
        if isinstance(node, _Definition) and any(
            d.lineno <= frame.f_lineno <= (d.end_lineno or 0)
            for d in node.decorator_list
        ):
            return node
    return None


def _definition_of(run: Run, function: object) -> _Definition | None:
    """The `def` of the model file that made this function."""
    if not isinstance(function, FunctionType):
        return None
    code = function.__code__
    if code.co_filename != str(run.path):
        return None
    for node in ast.walk(run.tree):
        if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            continue
        first = min([node.lineno, *(d.lineno for d in node.decorator_list)])
        if (node.name, first) == (code.co_name, code.co_firstlineno):
            return node
    return None


def _note_function(run: Run, target: Callable[..., object], frame: FrameType) -> None:
    """Note a requirement function of this model (REQ-DGN-041).

    It is judged after the statement, so that the model cannot catch the refusal.
    """
    held = target.func if isinstance(target, functools.partial) else target
    function = inspect.unwrap(held)
    node = _decorated(run, frame) or _definition_of(run, function)
    if node:
        run.functions.append((node.lineno, node.name))
    elif getattr(function, "__module__", None) == run.namespace["__name__"]:
        path = str(run.path)  # no `def` to be found: a lambda, or made by exec
        stack = traceback.walk_stack(frame)
        line = next((n for f, n in stack if f.f_code.co_filename == path), 0)
        run.functions.append((line, getattr(function, "__name__", "?")))


def _is_inner(cls: type) -> bool:
    """A class written inside a class, not inside a function."""
    return "." in cls.__qualname__ and "<locals>" not in cls.__qualname__


def _note_inner(run: Run, cls: type, frame: FrameType) -> None:
    if cls.__module__ == run.namespace["__name__"] and _is_inner(cls):
        node = _decorated(run, frame)
        run.inner[cls] = node.lineno if node else frame.f_lineno


def _declared(run: Run, target: Callable[..., object], frame: FrameType) -> None:
    """Take up what `requirement(...)` was applied to: a class or a function."""
    if isinstance(target, type):
        run.requirements.append(target)
        _note_inner(run, target, frame)
        _read(run, target)
    else:
        _note_function(run, target, frame)


def _read(run: Run, cls: type) -> None:
    """Note the finished rule of a requirement class of this model."""
    if cls.__module__ != run.namespace["__name__"] or "constraint" not in vars(cls):
        return
    path = str(run.path)
    lines = frozenset(
        line
        for frame, line in traceback.walk_stack(None)
        if frame.f_code.co_filename == path
    )
    place = (path, max(lines, default=0))
    try:
        constraint = vars(cls)["constraint"]
        run.rules[cls] = read_rule(constraint, run.trees, place, cls.__name__, lines)
    except RecursionError as error:
        raise _TooDeep from error


def model_file(folder: Path, module: str) -> Path:
    """The file of a model module; the plain one goes first."""
    pure = folder / f"{module}{PURE}{SUFFIX}"
    return pure if pure.is_file() else folder / f"{module}{SUFFIX}"


class _FromSource(importlib.machinery.SourceFileLoader):
    """Loads a model file from what is written: a compiled file that lies beside it
    could hold other code, and nobody would see it."""

    def get_code(self, fullname: str) -> CodeType:
        source = self.get_data(self.path)
        return compile(source, self.path, "exec", dont_inherit=True)


class _Finder(importlib.abc.MetaPathFinder):
    """Imports the model files of one folder while a model runs."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.loaded: set[str] = set()

    def find_spec(
        self,
        fullname: str,
        path: Sequence[str] | None,
        target: ModuleType | None = None,
    ) -> importlib.machinery.ModuleSpec | None:
        file = model_file(self.folder, fullname)
        if "." in fullname or not file.is_file():
            return None
        self.loaded.add(fullname)
        loader = _FromSource(fullname, str(file))
        return importlib.util.spec_from_loader(fullname, loader, origin=str(file))


@contextmanager
def running(path: Path, name: str) -> Generator[dict[str, object]]:
    """The namespace of the model; nothing built is collected while it is used."""
    module = ModuleType(name)
    module.__dict__.update(__file__=str(path), __builtins__=builtins)
    finder = _Finder(path.parent)
    enabled, bytecode = gc.isenabled(), sys.dont_write_bytecode
    gc.disable()
    sys.dont_write_bytecode = True  # an import must not write into the project
    sys.meta_path.insert(0, finder)
    sys.modules[name] = module
    try:
        yield module.__dict__
    finally:
        sys.meta_path.remove(finder)
        for loaded in [name, *finder.loaded]:
            sys.modules.pop(loaded, None)
        sys.dont_write_bytecode = bytecode
        if enabled:
            gc.enable()


def new_name() -> str:
    return f"_snakeoil_model_{next(_RUNS)}"


def parse(path: Path, source: str) -> ast.Module:
    try:
        tree = ast.parse(source, filename=str(path))
    except SyntaxError as error:
        raise ModelCodeError(str(path), error.lineno or 0, str(error.msg)) from error
    for first, second in itertools.pairwise(tree.body):
        if second.lineno <= (first.end_lineno or 0):
            reason = (
                "the overlay needs each statement of the module on lines of its own"
            )
            raise DefinitionError(str(path), second.lineno, reason)
    return tree


def _failure(path: Path, node: ast.stmt, error: BaseException) -> ModelCodeError:
    """The deepest place of the error that lies in the folder of the model."""
    place = (str(path), node.lineno)
    for frame in traceback.extract_tb(error.__traceback__):
        if Path(frame.filename).parent == path.parent:
            place = (frame.filename, frame.lineno or 0)
    reason = f"the code of the model failed: {type(error).__name__}: {error}"
    return ModelCodeError(*place, reason)


def execute(run: Run, node: ast.stmt) -> None:
    module = ast.Module(body=[node], type_ignores=[])
    code = compile(module, str(run.path), "exec", dont_inherit=True)
    try:
        exec(code, run.namespace)  # noqa: S102 - running the model is the overlay's job (maldun)
    except (KeyboardInterrupt, OverlayError, _TooDeep):
        raise
    except BaseException as error:
        raise _failure(run.path, node, error) from error


def is_definition(value: object) -> bool:
    """A class that says something in a model."""
    return isinstance(value, type) and (
        "__snakeoil_requirement__" in vars(value) or issubclass(value, _MODEL_BASES)
    )


def _defined(run: Run, seen: set[type]) -> list[type]:
    """The definitions of this model that have got their name since the last call."""
    own = run.namespace["__name__"]
    found = [
        value
        for name, value in list(run.namespace.items())
        if isinstance(value, type)
        and is_definition(value)
        and value.__module__ == own
        and value.__name__ == name
        and value not in seen
    ]
    seen.update(found)
    return found


def _called(run: Run, node: ast.expr) -> object:
    """What a name or `module.name` stands for after the run of the statement."""
    if isinstance(node, ast.Name):
        return run.namespace.get(node.id)
    if isinstance(node, ast.Attribute):
        return getattr(_called(run, node.value), node.attr, None)
    return None


def _says_something(run: Run, value: ast.expr) -> bool:
    """A call of the language or of a model class, or another name of a class."""
    if not isinstance(value, ast.Call):
        return is_definition(_called(run, value))
    target = _called(run, value.func)
    language = [getattr(vocabulary, n) for n in LANGUAGE_CALLS]
    return is_definition(target) or target in language


def _is_model_import(run: Run, node: ast.Import | ast.ImportFrom) -> bool:
    if isinstance(node, ast.ImportFrom):
        modules = [node.module or ""]
    else:
        modules = [a.name for a in node.names]
    known = (LANGUAGE, *OTHER_MODULES)
    return all(
        m.split(".")[0] in known or model_file(run.path.parent, m).is_file()
        for m in modules
    )


def _is_kept(run: Run, node: ast.stmt) -> bool:
    match node:
        case ast.ClassDef():
            return is_definition(run.namespace.get(node.name))
        case ast.Import() | ast.ImportFrom():
            return _is_model_import(run, node)
        case ast.Expr(value=ast.Constant(value=str())):
            return True
        case ast.Expr(value=value) | ast.Assign(value=value):
            return _says_something(run, value)
    return False


def _is_form(run: Run, func: ast.expr, form: str) -> bool:
    """A name of the language: by itself, an alias or `snakeoil.<name>`.

    A function of the model with that name is not it.
    """
    if isinstance(func, ast.Name):
        value = run.namespace.get(func.id)
        wanted = getattr(vocabulary, form)
        return value is wanted or (value is None and func.id == form)
    if isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name):
        module = run.namespace.get(func.value.id)
        return func.attr == form and (module is snakeoil or module is vocabulary)
    return False


def _unseen(run: Run, node: ast.stmt) -> None:
    renamed = _renamed(run, node)
    for found in ast.walk(node):
        _decorators(run, found, renamed)
        if not isinstance(found, ast.Call):
            continue
        name = getattr(found.func, "id", "")
        _class_form(run, found.func, renamed)
        if name in UNSEEN_CALLS:
            raise _lost(run, name, found.lineno)


def _renamed(run: Run, node: ast.stmt) -> dict[str, str]:
    """The names that building code gives to a form of a class, or to the library
    itself (`LANGUAGE`). Only a plain renaming or an import is followed."""
    names: dict[str, str] = {}
    for found in ast.walk(node):
        match found:
            case ast.Assign(targets=[ast.Name(id=target)], value=value):
                form = _form_of(run, value, names)
                if form is not None:
                    names[target] = form
            case ast.Import() | ast.ImportFrom():
                names.update(_imported(found))
    return names


def _imported(node: ast.Import | ast.ImportFrom) -> dict[str, str]:
    """What an import statement inside building code gives a name to."""
    if isinstance(node, ast.Import):
        return {a.asname or a.name: LANGUAGE for a in node.names if a.name == LANGUAGE}
    if (node.module or "").split(".")[0] != LANGUAGE:
        return {}
    meanings = {form: form for form in CLASS_FORMS} | {"vocabulary": LANGUAGE}
    return {
        a.asname or a.name: meanings[a.name] for a in node.names if a.name in meanings
    }


def _form_of(run: Run, func: ast.expr, renamed: dict[str, str]) -> str | None:
    """Which form of a class the expression stands for, if any."""
    match func:
        case ast.Name(id=name) if renamed.get(name) in CLASS_FORMS:
            return renamed[name]
        case ast.Attribute(value=ast.Name(id=module), attr=attr) if (
            renamed.get(module) == LANGUAGE and attr in CLASS_FORMS
        ):
            return attr
    return next((form for form in CLASS_FORMS if _is_form(run, func, form)), None)


def _decorators(run: Run, node: ast.AST, renamed: dict[str, str]) -> None:
    """A method under a form of a class is that form, too."""
    if isinstance(node, ast.FunctionDef):
        for decorator in node.decorator_list:
            _class_form(run, decorator, renamed)


def _class_form(run: Run, func: ast.expr, renamed: dict[str, str]) -> None:
    """Stop at a form of a class that building code would lose (REQ-DGN-050)."""
    form = _form_of(run, func, renamed)
    if form is not None:
        place = "in a class of its own at the top level"
        raise _lost(run, form, func.lineno, place)


def _lost(
    run: Run, name: str, line: int, where: str = "at the top level"
) -> DefinitionError:
    reason = f"'{name}' inside building code would be lost: write it {where}"
    return DefinitionError(str(run.path), line, reason)


def _usages(run: Run, node: ast.stmt, before: set[str]) -> None:
    for name in set(run.namespace) - before:
        if isinstance(run.namespace[name], _USAGES):
            reason = f"'{name}': part usages and the like cannot be built by code yet"
            raise DefinitionError(str(run.path), node.lineno, reason)


def _state(cls: type) -> list[tuple[str, str, int]]:
    """What a class holds, to see later whether code has changed it."""
    plain = [
        (k, "member", id(v))
        for k, v in vars(cls).items()
        if k[:2] != "__" or k.startswith("__snakeoil_")  # marks count too
    ]
    notes = vars(cls).get("__annotations__", {})
    doc = ("__doc__", "doc", id(vars(cls).get("__doc__")))
    return [*plain, *[(k, "type", id(v)) for k, v in notes.items()], doc]


def _check_limits(run: Run, step: Step) -> None:
    """Refuse a call of `limits` that ran and is not in the plain model.

    That is one in a statement that is not copied, such as a helper, whichever
    statement ran it, and one that a rule computed away.
    """
    computed = any(c in run.rules and run.rules[c].changed for c in step.classes)
    left_out = [s.node for s in [*run.steps, step] if not s.kept]
    for line in run.limits_lines:
        inside = any(n.lineno <= line <= (n.end_lineno or 0) for n in left_out)
        if computed or not step.kept or inside:
            raise _lost(run, "limits", line)


def _check_functions(run: Run) -> None:
    """The plain model has no place for a requirement function (REQ-DGN-041)."""
    if run.functions:
        line, name = run.functions[0]
        raise DefinitionError(str(run.path), line, NO_FUNCTION.format(name=name))


def _class_line(node: ast.stmt, tree: ast.Module, cls: type) -> int:
    """The line of the `class` that the statement ran; else that of the statement.

    A class made by a function is looked for in the whole file.
    """
    places = [node, tree] if "<locals>" in cls.__qualname__ else [node]
    for place in places:
        lines = [
            n.lineno
            for n in ast.walk(place)
            if isinstance(n, ast.ClassDef) and n.name == cls.__name__
        ]
        if len(lines) == 1:
            return lines[0]
    return node.lineno


def _note_derived(run: Run, node: ast.stmt) -> None:
    """Note each class of the model that derives from a requirement class.

    It is noted after the statement that made it, so that the model cannot drop it.
    """
    own = run.namespace["__name__"]
    marked = set(run.requirements)
    pending = list(run.requirements)
    while pending:
        below: list[type] = type.__subclasses__(pending.pop())
        # a marked one is in the list already; following it again makes chains slow
        pending += [cls for cls in below if cls not in marked]
        for cls in below:
            if cls.__module__ == own and cls not in run.derived:
                run.derived[cls] = _class_line(node, run.tree, cls)


def _step(run: Run, node: ast.stmt, seen: set[type]) -> Step:
    before = set(run.namespace)
    run.limits_lines.clear()
    run.inner.clear()
    execute(run, node)
    _check_functions(run)
    _note_derived(run, node)
    step = Step(node, _is_kept(run, node), _defined(run, seen))
    _check_limits(run, step)
    if not step.kept:
        _unseen(run, node)
        _usages(run, node, before)
    return step


def _nameless(run: Run, seen: set[type], line: int, found: dict[type, int]) -> None:
    """Note with the line each definition that has no name after a building statement."""
    own = run.namespace["__name__"]
    for value in gc.get_objects():
        if not isinstance(value, type) or value.__module__ != own or value in seen:
            continue
        if is_definition(value) and not _is_inner(value):
            found.setdefault(value, line)


def _lost_classes(run: Run, seen: set[type], nameless: dict[type, int]) -> None:
    """A definition that was built but has no name would be left out silently.

    A later statement may still name it, so this is judged after the whole run.
    """
    for cls, line in nameless.items():
        if cls not in seen:
            reason = (
                f"'{cls.__name__}' was built but has no name of its own in the module "
                "(two with the same name, or not stored with globals()[name] = ...)"
            )
            raise DefinitionError(str(run.path), line, reason)


def _lost_inner(run: Run, seen: set[type], inner: dict[type, int]) -> None:
    """A requirement class in a class that is not copied would be left out silently.

    One that a later statement names in the module is written under that name.
    """
    for cls, line in inner.items():
        if cls not in seen:
            reason = NO_INNER_CLASS.format(name=cls.__name__)
            raise DefinitionError(str(run.path), line, reason)


def _lost_versions(run: Run) -> None:
    """A version without the decorator would be left out silently (REQ-DGN-041).

    Judged at the end: a later statement may still apply the decorator.
    """
    for cls, line in run.derived.items():
        if "__snakeoil_requirement__" not in vars(cls):
            reason = NO_DECORATOR.format(name=cls.__name__)
            raise DefinitionError(str(run.path), line, reason)


def _changes(run: Run, snapshots: list[tuple[Step, type, object]]) -> None:
    for step, cls, state in snapshots:
        if run.namespace.get(cls.__name__) is not cls:
            reason = f"the definition '{cls.__name__}' made here is replaced later: two with the same name?"
            raise DefinitionError(str(run.path), step.node.lineno, reason)
        if step.kept and _state(cls) != state:
            reason = f"code changes '{cls.__name__}' after it is written here"
            raise DefinitionError(str(run.path), step.node.lineno, reason)


def _set_recursion_limit(tree: ast.Module) -> None:
    """Take the recursion limit of the file, as the translator does (REQ-TRN-010)."""
    try:
        recursion = read_limits(tree)[0].recursion
    except WrongLimits:
        return  # the check of the plain model says what is wrong
    if recursion:
        sys.setrecursionlimit(recursion)


def run_steps(run: Run) -> None:
    seen: set[type] = set()
    snapshots: list[tuple[Step, type, object]] = []
    nameless: dict[type, int] = {}
    inner: dict[type, int] = {}
    run.trees[str(run.path)] = run.tree
    _set_recursion_limit(run.tree)  # for the whole run: the process is the model's own
    with _watching_limits(run), _reading_rules(run):
        for node in run.tree.body:
            step = _step(run, node, seen)
            if not step.kept:
                _nameless(run, seen, node.lineno, nameless)
                inner.update(run.inner)
            run.steps.append(step)
            snapshots += [(step, cls, _state(cls)) for cls in step.classes]
    _lost_versions(run)
    _changes(run, snapshots)
    _lost_inner(run, seen, inner)
    _lost_classes(run, seen, nameless)
