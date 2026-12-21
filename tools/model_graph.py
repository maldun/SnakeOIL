# SPDX-License-Identifier: MPL-2.0
"""Do two SysML models have the same structure? (REQ-REF-015, REQ-REF-016, amendment A-48)

The input is the dump of a resolved model (`Dump.java`, see `tools/model_compare.py`).
Each element becomes a node labelled by its kind and attributes, without its name. An edge
is an ownership or a reference (typing, redefinition, chaining, connection end). Two models
have the same structure when their graphs are isomorphic. Accepted deviations are edits of
a graph, each with a count, so that a difference nobody listed, and a listed deviation that
did not occur, are both reported.

Usage: python tools/model_graph.py <expected.sysml> <actual.sysml> [--dot <prefix>]
"""

import hashlib
import re
import sys
import tomllib
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

_MARK = re.compile(r"(?<![\w'])(\w+)(=|->)")
_NAME = "declaredName"
_SKIPPED = {_NAME, "position"}
_ROUNDS = 8
_STEPS = 200_000


@dataclass
class Graph:
    """Nodes (id to label), ownership and reference edges `(from, label, to)`, and names."""

    labels: dict[int, str] = field(default_factory=dict)
    edges: list[tuple[int, str, int]] = field(default_factory=list)
    names: dict[int, str] = field(default_factory=dict)
    kinds: dict[int, str] = field(default_factory=dict)

    def owner(self, node: int) -> int | None:
        for a, label, b in self.edges:
            if b == node and label.startswith("own:"):
                return a
        return None

    def path(self, node: int) -> str:
        parts: list[str] = []
        current: int | None = node
        while current is not None:
            parts.append(self.names.get(current) or f"<{self.kinds[current]}>")
            current = self.owner(current)
        return "::".join(reversed(parts))

    def drop(self, doomed: set[int]) -> None:
        for node in doomed:
            for table in (self.labels, self.names, self.kinds):
                table.pop(node, None)
        self.edges = [
            e for e in self.edges if e[0] not in doomed and e[2] not in doomed
        ]
        touched = {n for e in self.edges for n in (e[0], e[2])}
        for node in [
            n for n, k in self.kinds.items() if k == "outside" and n not in touched
        ]:
            for table in (self.labels, self.names, self.kinds):
                table.pop(node, None)

    def below(self, node: int) -> set[int]:
        found = {node}
        todo = [node]
        while todo:
            here = todo.pop()
            for a, label, b in self.edges:
                if a == here and label.startswith("own:") and b not in found:
                    found.add(b)
                    todo.append(b)
        return found


def _marks(rest: str) -> tuple[dict[str, str], list[tuple[str, str]]]:
    """The `name: value` attributes and the `name -> target` references of a dump line."""
    marks = list(_MARK.finditer(rest))
    attributes: dict[str, str] = {}
    references: list[tuple[str, str]] = []
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(rest)
        value = rest[mark.end() : end].strip()
        if mark.group(2) == "->":
            references.append((mark.group(1), value))
        else:
            attributes[mark.group(1)] = " ".join(value.split())
    return attributes, references


def _parse(
    dump: str,
) -> tuple[
    dict[int, tuple[str, dict[str, str], list[tuple[str, str]]]], dict[int, int]
]:
    """The lines of a dump as nodes `(kind, attributes, references)` and their parents."""
    nodes: dict[int, tuple[str, dict[str, str], list[tuple[str, str]]]] = {}
    parent: dict[int, int] = {}
    stack: list[int] = []
    for line in dump.splitlines():
        if not line.strip():
            continue
        depth = (len(line) - len(line.lstrip(" "))) // 2
        kind, _, rest = line.strip().partition(" ")
        attributes, references = _marks(rest)
        node = len(nodes)
        nodes[node] = (kind, attributes, references)
        del stack[depth:]
        if stack:
            parent[node] = stack[-1]
        stack.append(node)
    return nodes, parent


def _owner(parent: dict[int, int], keep: set[int], node: int) -> int | None:
    """The nearest owner that is an element and not a membership."""
    up = parent.get(node)
    while up is not None and up not in keep:
        up = parent.get(up)
    return up


def _qualified_names(
    nodes: dict[int, tuple[str, dict[str, str], list[tuple[str, str]]]],
    parent: dict[int, int],
    keep: set[int],
) -> dict[int, str]:
    """`::A::b` for each element, with `<n>` for an element without a name (the root has none)."""
    found: dict[int, str] = {}

    def qname(node: int) -> str:
        if node not in found:
            up = _owner(parent, keep, node)
            name = nodes[node][1].get(_NAME)
            found[node] = "" if up is None else qname(up) + "::" + (name or f"<{node}>")
        return found[node]

    for node in keep:
        qname(node)
    return found


def _generic(key: str, root_name: str) -> str:
    """An element the pilot makes up inside the package, such as the conjugate of a port: no name counts."""
    parts = key[len(root_name) :].split("::")[1:]
    return "(own)" + "".join(
        "::~*" if part.startswith("~") else "::*" for part in parts
    )


def _resolve(key: str, by_name: dict[str, int], root_name: str) -> list[int | str]:
    """What a reference points at: elements of the model (a chain gives one for each part) or a label."""
    if key in by_name:
        return [by_name[key]]
    if key.startswith("chain(") and key.endswith(")"):
        parts = [by_name.get(part) for part in key[6:-1].split(".")]
        if all(part is not None for part in parts):
            return [part for part in parts if part is not None]
        return ["chain of elements the pilot makes up"]
    if root_name and key.startswith(root_name + "::"):
        return [_generic(key, root_name)]
    return [key]


def _own_edge(
    nodes: dict[int, tuple[str, dict[str, str], list[tuple[str, str]]]],
    parent: dict[int, int],
    keep: set[int],
    node: int,
    up: int,
) -> tuple[int, str, int]:
    """The edge from the owner to a node, with the membership folded into its label."""
    wrapper = parent.get(node)
    inner = wrapper is not None and wrapper not in keep
    via = nodes[wrapper][0] if wrapper is not None and inner else "owns"
    place = nodes[wrapper][1].get("position") if wrapper is not None and inner else None
    return (up, f"own:{via}" + (f"#{place}" if place else ""), node)


def _reference_edges(
    graph: Graph,
    nodes: dict[int, tuple[str, dict[str, str], list[tuple[str, str]]]],
    node: int,
    by_name: dict[str, int],
    root_name: str,
    outside: dict[str, int],
) -> None:
    """The reference edges of a node; a target outside the model becomes an `outside` node."""
    for label, target in nodes[node][2]:
        steps = _resolve(target.replace("'", ""), by_name, root_name)
        for index, step in enumerate(steps):
            found = _target_node(graph, nodes, step, outside)
            suffix = f".{index}" if len(steps) > 1 else ""
            graph.edges.append((node, f"ref:{label}{suffix}", found))


def _target_node(
    graph: Graph,
    nodes: dict[int, tuple[str, dict[str, str], list[tuple[str, str]]]],
    step: int | str,
    outside: dict[str, int],
) -> int:
    """The node a reference step points at; a label becomes an `outside` node."""
    if isinstance(step, int):
        return step
    found = outside.setdefault(step, max(nodes, default=0) + 1 + len(outside))
    if found not in graph.labels:
        graph.labels[found] = f"outside {step}"
        graph.kinds[found] = "outside"
    return found


def build(dump: str) -> Graph:
    """The graph of a dumped model: memberships are folded into the label of the edge."""
    nodes, parent = _parse(dump)
    keep = {n for n, (kind, _, _) in nodes.items() if not kind.endswith("Membership")}
    graph = Graph()
    for node in sorted(keep):
        kind, attributes, _ = nodes[node]
        graph.kinds[node] = kind
        if _NAME in attributes:
            graph.names[node] = attributes[_NAME]
        shown = " ".join(
            f"{k}={v}" for k, v in sorted(attributes.items()) if k not in _SKIPPED
        )
        graph.labels[node] = f"{kind} {shown}".strip()
        up = _owner(parent, keep, node)
        if up is not None:
            graph.edges.append(_own_edge(nodes, parent, keep, node, up))
    qualified = _qualified_names(nodes, parent, keep)
    by_name = {
        qualified[n].lstrip(":").replace("'", ""): n for n in sorted(keep, reverse=True)
    }
    roots = [
        n
        for n in sorted(keep)
        if nodes[n][0] == "Package" and _owner(parent, keep, n) is not None
    ]
    root_name = nodes[roots[0]][1].get(_NAME, "").replace("'", "") if roots else ""
    outside: dict[str, int] = {}
    for node in sorted(keep):
        _reference_edges(graph, nodes, node, by_name, root_name, outside)
    return graph


def colours(graph: Graph, rounds: int = _ROUNDS) -> list[dict[int, str]]:
    """The colour of every node after 0, 1, ... rounds of refinement over all edges."""
    out: dict[int, list[tuple[str, int]]] = defaultdict(list)
    into: dict[int, list[tuple[str, int]]] = defaultdict(list)
    for a, label, b in graph.edges:
        out[a].append((label, b))
        into[b].append((label, a))
    colour = {
        n: hashlib.sha1(label.encode(), usedforsecurity=False).hexdigest()[:12]
        for n, label in graph.labels.items()
    }
    history = [colour]
    for _ in range(rounds):
        colour = {
            n: hashlib.sha1(
                (
                    colour[n]
                    + "|"
                    + ",".join(sorted(f"{lab}>{colour[b]}" for lab, b in out[n]))
                    + "|"
                    + ",".join(sorted(f"{lab}<{colour[a]}" for lab, a in into[n]))
                ).encode(),
                usedforsecurity=False,
            ).hexdigest()[:12]
            for n in graph.labels
        }
        history.append(colour)
    return history


class _Matcher:
    """A search for a one-to-one match of two graphs whose colours agree."""

    def __init__(self, one: Graph, other: Graph) -> None:
        self.ca, self.cb = colours(one)[-1], colours(other)[-1]
        size = Counter(self.ca.values())
        self.order = sorted(one.labels, key=lambda n: (size[self.ca[n]], self.ca[n], n))
        self.free: dict[str, list[int]] = defaultdict(list)
        for n in other.labels:
            self.free[self.cb[n]].append(n)
        self.ea = set(one.edges)
        self.eb = set(other.edges)
        self.mapping: dict[int, int] = {}
        self.used: set[int] = set()
        self.steps = 0

    def consistent(self, a: int, b: int) -> bool:
        """Do the edges between `a` and the nodes mapped so far exist between `b` and their images?"""
        return all(
            self.has_image(x, label, y, a, b) for x, label, y in self.ea if a in (x, y)
        )

    def has_image(self, x: int, label: str, y: int, a: int, b: int) -> bool:
        """An edge at `a`: its image exists, or one of its ends is not mapped yet."""
        image_x = b if x == a else self.mapping.get(x)
        image_y = b if y == a else self.mapping.get(y)
        if image_x is None or image_y is None:
            return True
        return (image_x, label, image_y) in self.eb

    def search(self, index: int) -> bool | None:
        if index == len(self.order):
            return self.complete()
        node = self.order[index]
        for candidate in self.free[self.ca[node]]:
            self.steps += 1
            if self.steps > _STEPS:
                return None
            answer = self.attempt(node, candidate, index)
            if answer is not False:
                return answer
        return False

    def attempt(self, node: int, candidate: int, index: int) -> bool | None:
        """Try one candidate: False if it does not fit or leads nowhere."""
        if candidate in self.used or not self.consistent(node, candidate):
            return False
        return self.assign(node, candidate, index)

    def complete(self) -> bool:
        """Every edge of the first graph has its image in the second."""
        return all(
            (self.mapping[a], label, self.mapping[b]) in self.eb
            for a, label, b in self.ea
        )

    def assign(self, node: int, candidate: int, index: int) -> bool | None:
        """Map `node` to `candidate` and search on; the mapping is undone after a no."""
        self.mapping[node] = candidate
        self.used.add(candidate)
        answer = self.search(index + 1)
        if answer is False:
            del self.mapping[node]
            self.used.discard(candidate)
        return answer


def isomorphic(one: Graph, other: Graph) -> tuple[bool | None, dict[int, int]]:
    """Exact check after the colours agree: the answer (`None` when the search is too long) and the match."""
    matcher = _Matcher(one, other)
    return matcher.search(0), dict(matcher.mapping)


# ---- accepted deviations: edits of a graph, each with a count


def apply_edits(
    graph: Graph,
    side: str,
    edits: list[dict[str, object]],
    applied: list[str] | None = None,
) -> list[str]:
    """Apply the edits of `side`; return a message for each edit that did not match its count."""
    problems: list[str] = []
    for edit in edits:
        if edit["side"] == side:
            problems += _apply_edit(graph, side, edit, applied)
    return problems


def _apply_edit(
    graph: Graph, side: str, edit: dict[str, object], applied: list[str] | None
) -> list[str]:
    """Apply one edit; a message if it did not match its count (or is unknown)."""
    label = f"{edit['deviation']} {edit['op']} {edit['kind']}"
    wanted = int(str(edit.get("count", 1)))
    if edit["op"] == "delete":
        hits = _select(graph, edit)
        if len(hits) != wanted:
            return [
                f"{label}: matched {len(hits)} on the {side} side, expected {wanted}"
            ]
        doomed: set[int] = set()
        for node in hits:
            doomed |= graph.below(node)
            _note(applied, edit, side, graph.path(node))
        graph.drop(doomed)
        return []
    if edit["op"] == "inline":
        found = _inline(graph, str(edit["kind"]))
        _note(applied, edit, side, f"{found} definition(s) folded into their usage")
        if found != wanted:
            return [f"{label}: matched {found} on the {side} side, expected {wanted}"]
        return []
    return [f"{label}: unknown operation {edit['op']!r}"]


def _note(
    applied: list[str] | None, edit: dict[str, object], side: str, where: str
) -> None:
    if applied is not None:
        applied.append(
            f"{edit['deviation']}: {edit['op']} {edit['kind']} on the {side} side: {where}"
        )


def _select(graph: Graph, edit: dict[str, object]) -> list[int]:
    return [
        node
        for node, kind in sorted(graph.kinds.items())
        if kind == edit["kind"] and _matches(graph, edit, node)
    ]


def _matches(graph: Graph, edit: dict[str, object], node: int) -> bool:
    """Does the node meet the `owner`, `owner_child` and `reference` conditions of an edit?"""
    up = graph.owner(node)
    if "owner" in edit and (up is None or graph.kinds[up] != edit["owner"]):
        return False
    if "owner_child" in edit and (
        up is None or not _has_child_kind(graph, up, str(edit["owner_child"]))
    ):
        return False
    if "reference" in edit:
        return _refers_to(graph, node, str(edit["reference"]))
    return True


def _has_child_kind(graph: Graph, owner: int, kind: str) -> bool:
    """Does the owner own an element of this kind?"""
    return any(
        a == owner and label.startswith("own:") and graph.kinds[b] == kind
        for a, label, b in graph.edges
    )


def _refers_to(graph: Graph, node: int, text: str) -> bool:
    """Does the node reference an element whose label or name has this text?"""
    return any(
        a == node
        and label.startswith("ref:")
        and text in graph.labels[b] + " " + graph.names.get(b, "")
        for a, label, b in graph.edges
    )


def _inline(graph: Graph, kind: str) -> int:
    """A definition used only through one typing moves its members into the usage (D-7)."""
    count = 0
    for definition in [n for n, k in sorted(graph.kinds.items()) if k == kind]:
        typings = [
            (a, b)
            for a, label, b in graph.edges
            if b == definition and label == "ref:type"
        ]
        if len(typings) != 1:
            continue
        typing = typings[0][0]
        usage = graph.owner(typing)
        if usage is None:
            continue
        members = [
            (label, b)
            for a, label, b in graph.edges
            if a == definition and label.startswith("own:")
        ]
        graph.edges = [
            e
            for e in graph.edges
            if not (e[0] == definition and e[1].startswith("own:"))
        ]
        graph.edges += [(usage, label, b) for label, b in members]
        graph.drop({typing, definition})
        count += 1
    return count


@dataclass
class Result:
    """The verdict: equal or not, what differs, and what the edits did not match."""

    equal: bool  # the graphs are isomorphic and every edit matched its count
    undecided: bool = False
    differences: list[str] = field(default_factory=list)
    unmatched_edits: list[str] = field(default_factory=list)
    renames: list[str] = field(
        default_factory=list
    )  # names that differ between matched elements
    accepted: list[str] = field(default_factory=list)  # what each edit removed


def compare(
    expected: str, actual: str, edits: list[dict[str, object]] | None = None
) -> Result:
    """Compare two dumped models; `edits` lists accepted deviations of either side."""
    one, other = build(expected), build(actual)
    accepted: list[str] = []
    problems = apply_edits(one, "original", edits or [], accepted) + apply_edits(
        other, "translated", edits or [], accepted
    )
    ha, hb = colours(one), colours(other)
    if Counter(ha[-1].values()) == Counter(hb[-1].values()):
        answer, match = isomorphic(one, other)
        if answer is None:
            return Result(
                False,
                True,
                ["the match is not unique and the search ended: not decided"],
                problems,
                [],
                accepted,
            )
        if answer:
            renames = sorted(
                {
                    f"{one.names[a]} -> {other.names[b]}"
                    for a, b in match.items()
                    if a in one.names
                    and b in other.names
                    and one.names[a] != other.names[b]
                }
            )
            return Result(not problems, False, [], problems, renames, accepted)
    return Result(
        False, False, _differences(one, ha, other, hb), problems, [], accepted
    )


def _differences(
    one: Graph, ha: list[dict[int, str]], other: Graph, hb: list[dict[int, str]]
) -> list[str]:
    """The nodes whose neighbourhood (one round) has no partner on the other side."""
    round_one = 1
    left = Counter(ha[round_one].values()) - Counter(hb[round_one].values())
    right = Counter(hb[round_one].values()) - Counter(ha[round_one].values())
    found = []
    for tag, graph, history, surplus in (("-", one, ha, left), ("+", other, hb, right)):
        budget = dict(surplus)
        for node in sorted(graph.labels):
            colour = history[round_one][node]
            if budget.get(colour, 0) > 0:
                budget[colour] -= 1
                found.append(f"{tag} {graph.labels[node]} @ {graph.path(node)}")
    return found


def dot(graph: Graph, bad: set[int], title: str) -> str:
    """A picture of the graph for the review: the nodes in `bad` are red."""
    ids = {n: i for i, n in enumerate(sorted(graph.labels))}
    lines = [
        f'digraph G {{ rankdir=LR; label="{title}"; node [shape=box,fontsize=9,style=filled];'
    ]
    for node, label in sorted(graph.labels.items()):
        fill = "#f08080" if node in bad else "#eef3f8"
        name = graph.names.get(node, "")
        shown = (label[:40] + ("\\n" + name if name else "")).replace('"', "'")
        lines.append(f'  n{ids[node]} [label="{shown}", fillcolor="{fill}"];')
    for a, label, b in graph.edges:
        style = "dashed" if label.startswith("ref:") else "solid"
        lines.append(
            f'  n{ids[a]} -> n{ids[b]} [label="{label.split(":", 1)[1]}", style={style}];'
        )
    lines.append("}")
    return "\n".join(lines)


def _port_edits(port: str) -> list[dict[str, object]]:
    """The accepted edits of an OMG port, from tests/helpers/omg_patterns.toml."""
    path = Path(__file__).resolve().parents[1] / "tests/helpers/omg_patterns.toml"
    edits: list[dict[str, object]] = tomllib.loads(path.read_text("utf-8"))[port][
        "edits"
    ]
    return edits


def _print(result: Result) -> None:
    """The accepted edits, the renamed elements, the failed edits and the differences."""
    for line in result.accepted:
        print("accepted   ", line)
    for line in result.renames:
        print("renamed    ", line)
    for line in result.unmatched_edits:
        print("EDIT FAILED", line)
    print("\n".join(result.differences) if result.differences else "same structure")


def main(arguments: list[str]) -> int:
    """Compare two dumps; with `--port <name>` apply the accepted edits of that OMG port."""
    port = arguments[arguments.index("--port") + 1] if "--port" in arguments else None
    paths = [a for a in arguments if not a.startswith("--") and a != port]
    if len(paths) != 2:
        print(
            "usage: model_graph.py <expected.model> <actual.model> [--port <name>]"
            "  (dumps of Dump.java; the edits are read from tests/helpers/omg_patterns.toml)",
            file=sys.stderr,
        )
        return 2
    edits = _port_edits(port) if port else []
    result = compare(
        Path(paths[0]).read_text("utf-8"), Path(paths[1]).read_text("utf-8"), edits
    )
    _print(result)
    return 0 if result.equal else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
