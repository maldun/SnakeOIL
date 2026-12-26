# SPDX-License-Identifier: MPL-2.0
"""The text of a part or requirement class that exists only at run time.

Whatever such a class holds and has no place in the text is refused, never left out.
"""

import ast
import inspect
import keyword
import unicodedata
from typing import Literal, get_args, get_origin

from snakeoil import vocabulary
from snakeoil.overlay.constants import MARKS, SCALAR_TYPES, TAKEN
from snakeoil.overlay.problems import DefinitionError
from snakeoil.overlay.rules import Rule, plain_value, read_rule

_GENERIC = ("attribute", "Conjugate", "Ref", "Many", "Port")


def quoted(value: object) -> str:
    """The literal as the project writes it: text in double quotes where it can."""
    text = repr(value)
    if isinstance(value, str) and text.startswith("'") and '"' not in value:
        return f'"{text[1:-1]}"'
    return text


class Emitter:
    """Writes built classes; `used` collects the names of the language they need."""

    def __init__(
        self, namespace: dict[str, object], rules: dict[type, Rule], file: str
    ) -> None:
        self.namespace, self.rules, self.file = namespace, rules, file
        self.used: set[str] = set()
        self.line = 0
        self.rule_line: int | None = None  # of the class written last

    def refuse(self, reason: str) -> DefinitionError:
        return DefinitionError(self.file, self.line, reason)

    def text(self, cls: type, line: int) -> str:
        """The class as source text; `line` is the statement that built it."""
        self.line, self.rule_line = line, None
        self.name_of_definition(cls.__name__)
        if "__snakeoil_requirement__" in vars(cls):
            return self.requirement(cls)
        if issubclass(cls, vocabulary.Part):
            return self.part(cls)
        raise self.refuse(
            f"'{cls.__name__}': only parts and requirements can be built by code yet"
        )

    def name_of_definition(self, name: str) -> None:
        plain = (
            name.isidentifier()
            and not keyword.iskeyword(name)
            and unicodedata.normalize("NFKC", name) == name
        )
        if not plain:
            raise self.refuse(f"'{name}' cannot be the name of a definition")
        if name in TAKEN:
            raise self.refuse(
                f"the name '{name}' is already used by Python or snakeoil"
            )

    def language(self, name: str) -> str:
        self.used.add(name)
        return name

    def marks(self, cls: type) -> list[str]:
        return [
            f"@{self.language(m)}" for m in MARKS if f"__snakeoil_{m}__" in vars(cls)
        ]

    def class_name(self, cls: type) -> str:
        """The name under which the plain model can reach the class."""
        if cls in SCALAR_TYPES:
            return cls.__name__
        if getattr(vocabulary, cls.__name__, None) is cls:
            return self.language(cls.__name__)
        if self.namespace.get(cls.__name__) is cls:
            return cls.__name__
        raise self.refuse(f"the type '{cls.__name__}' has no name in the module")

    def annotation(self, value: object) -> str:
        if isinstance(value, str):
            return value
        if isinstance(value, type):
            return self.class_name(value)
        origin = get_origin(value)
        if origin is Literal:
            return f"{self.literal_type()}[{', '.join(map(repr, get_args(value)))}]"
        name = getattr(origin, "__name__", "")
        if name not in _GENERIC or getattr(vocabulary, name) is not origin:
            raise self.refuse(f"the type '{value}' cannot be written")
        inner = ", ".join(self.annotation(a) for a in get_args(value))
        return f"{self.language(name)}[{inner}]"

    def literal_type(self) -> str:
        self.used.add("typing.Literal")
        return "Literal"

    def docstring(self, cls: type) -> list[str]:
        text = vars(cls).get("__doc__")
        if not isinstance(text, str) or not text.strip():
            return []
        text = inspect.cleandoc(text)
        if '"""' in text or "\\" in text or text.endswith('"'):
            return [f"    {text!r}"]
        first, *rest = f'"""{text}"""'.split("\n")
        return [f"    {first}", *[f"    {r}".rstrip() for r in rest]]

    def head(self, cls: type, bases: str) -> list[str]:
        return [*self.marks(cls), f"class {cls.__name__}{bases}:"]

    def members(self, cls: type) -> dict[str, object]:
        return {
            k: v
            for k, v in vars(cls).items()
            if not (k.startswith("__") and k.endswith("__"))
        }

    def attribute(
        self, name: str, annotation: object, members: dict[str, object]
    ) -> str:
        line = f"    {name}: {self.annotation(annotation)}"
        if name not in members:
            return line
        default = plain_value(members[name])
        if default is None:
            reason = f"the value of '{name}' is {members[name]!r}, not a number, text or truth value"
            raise self.refuse(reason)
        return f"{line} = {quoted(default)}"

    def part(self, cls: type) -> str:
        annotations: dict[str, object] = vars(cls).get("__annotations__", {})
        members = self.members(cls)
        for name in members:
            if name not in annotations:
                reason = (
                    f"'{cls.__name__}.{name}' has no annotation and cannot be written"
                )
                raise self.refuse(reason)
        body = [self.attribute(n, a, members) for n, a in annotations.items()]
        bases = ", ".join(self.class_name(b) for b in cls.__bases__)
        doc = self.docstring(cls)
        if doc and body:
            doc.append("")
        return "\n".join([*self.head(cls, f"({bases})"), *(doc + body or ["    pass"])])

    def requirement(self, cls: type) -> str:
        members = self.members(cls)
        members.pop("__snakeoil_requirement__", None)
        extra = sorted(set(members) - {"subject", "constraint"})
        if extra or cls.__bases__ != (object,):
            shown = ", ".join(extra) or "a base class"
            raise self.refuse(f"'{cls.__name__}' holds what cannot be written: {shown}")
        identifier = vars(cls).get("__snakeoil_requirement__")
        lines = [f"@{self.language('requirement')}(id={quoted(identifier)})"]
        lines += self.head(cls, "")
        lines += self.docstring(cls)
        lines += self.body(cls, members)
        return "\n".join(lines)

    def body(self, cls: type, members: dict[str, object]) -> list[str]:
        subject = members.get("subject")
        lines = [""] if self.docstring(cls) else []
        if not isinstance(subject, type):
            raise self.refuse(f"'{cls.__name__}' has no subject: write subject = Part")
        part = self.class_name(subject)
        lines.append(f"    subject = {part}")
        if "constraint" in members:
            rule = self.rules.get(cls) or self.unread(cls, members["constraint"])
            lines += self.constraint(rule, part)
            if rule.file == self.file:
                self.rule_line = rule.line
        return lines

    def unread(self, cls: type, constraint: object) -> Rule:
        """A rule that `requirement(...)` of the run has not read: read it now."""
        return read_rule(constraint, {}, (self.file, self.line), cls.__name__)

    def constraint(self, rule: Rule, part: str) -> list[str]:
        for node in ast.walk(rule.body):
            if isinstance(node, ast.Name) and node.id in ("implies", "always"):
                self.language(node.id)
        body = ast.unparse(rule.body)
        if not rule.is_function:
            return [f"    constraint = lambda {rule.parameter}: {body}"]
        return [
            "",
            "    @staticmethod",
            f"    def constraint({rule.parameter}: {part}) -> bool:",
            f"        return {body}",
        ]
