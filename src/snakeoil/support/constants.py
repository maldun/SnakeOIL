# SPDX-License-Identifier: MPL-2.0
"""Constants of the package (A-54, REQ-NFR code standard)."""

import ast
import re
from collections.abc import Mapping
from types import MappingProxyType
from typing import Final

COMPARE_OPS: Final[Mapping[type[ast.cmpop], str]] = MappingProxyType(
    {
        ast.Lt: "<",
        ast.LtE: "<=",
        ast.Eq: "==",
        ast.NotEq: "!=",
        ast.GtE: ">=",
        ast.Gt: ">",
    }
)

ARITHMETIC_OPS: Final[Mapping[type[ast.operator], str]] = MappingProxyType(
    {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}
)

SYSML_KEYWORDS: Final[frozenset[str]] = frozenset(
    {
        "about",
        "abstract",
        "accept",
        "action",
        "actor",
        "after",
        "alias",
        "all",
        "allocate",
        "allocation",
        "analysis",
        "and",
        "as",
        "assert",
        "assign",
        "assume",
        "at",
        "attribute",
        "bind",
        "binding",
        "by",
        "calc",
        "case",
        "comment",
        "concern",
        "connect",
        "connection",
        "constant",
        "constraint",
        "crosses",
        "decide",
        "def",
        "default",
        "defined",
        "dependency",
        "derived",
        "do",
        "doc",
        "else",
        "end",
        "entry",
        "enum",
        "event",
        "exhibit",
        "exit",
        "expose",
        "filter",
        "first",
        "flow",
        "for",
        "fork",
        "frame",
        "from",
        "hastype",
        "if",
        "implies",
        "import",
        "in",
        "include",
        "individual",
        "inout",
        "interface",
        "istype",
        "item",
        "join",
        "language",
        "loop",
        "merge",
        "message",
        "meta",
        "metadata",
        "nonunique",
        "not",
        "objective",
        "occurrence",
        "of",
        "or",
        "ordered",
        "out",
        "package",
        "parallel",
        "part",
        "perform",
        "port",
        "private",
        "protected",
        "public",
        "redefines",
        "ref",
        "references",
        "render",
        "rendering",
        "rep",
        "require",
        "requirement",
        "return",
        "satisfy",
        "send",
        "snapshot",
        "specializes",
        "stakeholder",
        "standard",
        "state",
        "subject",
        "subsets",
        "succession",
        "terminate",
        "then",
        "timeslice",
        "to",
        "transition",
        "until",
        "use",
        "variant",
        "variation",
        "verification",
        "verify",
        "via",
        "view",
        "viewpoint",
        "when",
        "while",
        "xor",
    }
)

PLAIN_NAME: Final = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
ROOT: Final = "$"
"""The root of the namespace in a SysML name: `$::package::Class` (A-99)."""

MAX_INTEGER: Final = (
    2**31 - 1
)  # the pilot reads an integer literal as 32 bit, without its sign

PILOT_INTEGERS: Final = (
    f"the integers the pilot reads ({-MAX_INTEGER} to {MAX_INTEGER})"
)

COMMENT_JOINT: Final = re.compile(r"(?<=/)(?=\*)|(?<=\*)(?=/)")

LIMIT: Final = 40

CLASS_MARKS: Final = ("abstract", "private", "public", "usage")

# a shortened text keeps `LIMIT - len(ELLIPSIS)` characters
ELLIPSIS: Final = "..."

# How tightly an operator binds, loosest first (KerML precedence; 3 is left free).
IMPLIES: Final = 1
OR: Final = 2
AND: Final = 4
EQUALITY: Final = 5
ORDER: Final = 6
SUM: Final = 7
PRODUCT: Final = 8
UNARY: Final = 9
ATOM: Final = 10

# the level of each operator of a comparison, a boolean or an arithmetic operation
OPERATOR_LEVELS: Final = MappingProxyType(
    {
        "or": OR,
        "and": AND,
        "==": EQUALITY,
        "!=": EQUALITY,
        "<": ORDER,
        "<=": ORDER,
        ">=": ORDER,
        ">": ORDER,
        "+": SUM,
        "-": SUM,
        "*": PRODUCT,
        "/": PRODUCT,
    }
)

LIBRARY_PACKAGES: Final = MappingProxyType(
    {
        "isq": "ISQ",
        "scalar_values": "ScalarValues",
    }
)

# a plain model made by the overlay is `<module>.pure.pyoil`
PURE: Final = ".pure"

# the head of a plain model made by the overlay, and its fingerprints (rules 5 and 6)
HEADER_START: Final = "# Made by the SnakeOIL overlay from "
INPUT_LINE: Final = "# overlay-input: "  # then fingerprint and name of one file read
BODY_LINE: Final = "# overlay-body: "  # then the fingerprint of what follows
LISTING: Final = "."  # the name under which the folder's own list of files is noted
DIGEST_LENGTH: Final = 32
