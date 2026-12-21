# SPDX-License-Identifier: MPL-2.0
"""Names of a translation in the style of the OMG originals (A-57, A-58, REQ-CHK-017).

The translator writes names as they are in the model (`max_safe`, `class Lamp`). The OMG
examples write camel case and usages with a small first letter (`maxSafe`, `part lamp`).
The comparison with an original converts the names of the translation first, by the rules
the writer applied before A-57:
- underscores between two letters or digits are removed and the next character is
  capitalized, but not between two digits (the withdrawn REQ-SWR-014);
- a usage that starts with a capital (`part Lamp {`) and the references to it get a small
  first letter; a name after `:`, `:>`, `~` or `def` names a type and is left alone;
- the subject reference `_SnakeGame` (A-58) becomes `snakeGame`.

    python tools/model_names.py <translation.sysml>      # the converted text on stdout
"""

import re
import sys
from pathlib import Path
from typing import Final

# Not names: comments, strings and quoted names. Then the signs that mark a type, then names.
_TOKEN: Final = re.compile(
    r"/\*.*?\*/|//[^\n]*|\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'|::>|:>>|:>|::|:|~"
    r"|[A-Za-z_][A-Za-z0-9_]*",
    re.DOTALL,
)
_SEPARATOR: Final = re.compile(r"(?<=[^\W_])_+([^\W_])")
_PORT_ENDING: Final = "_Port"
_TYPE_SIGNS: Final = frozenset({":", ":>", "~", "def"})
_USAGE_KEYWORDS: Final = frozenset({"part", "action", "state", "ref"})


def camel(name: str) -> str:
    """`max_safe` gives `maxSafe`, `a__b` gives `aB`, `r1_1` stays; other underscores stay."""
    return _SEPARATOR.sub(_joined, name)


def _joined(match: re.Match[str]) -> str:
    before = match.string[match.start() - 1]
    if before.isdigit() and match[1].isdigit():
        return match[0]
    return match[1].upper()


def lower_camel(name: str) -> str:
    """Camel case with a lower-case first letter if an underscore was removed."""
    result = camel(name)
    return result[:1].lower() + result[1:] if result != name else name


def upper_camel(name: str) -> str:
    """Camel case with an upper-case first letter: the package of `thermostat_structure`."""
    result = camel(name)
    return result[:1].upper() + result[1:]


def lower_first(name: str) -> str:
    """Camel case with a lower-case first letter: the usage `SendOnOffCmd`."""
    result = camel(name)
    return result[:1].lower() + result[1:]


def port_definition(name: str) -> str:
    """`Heater_Coil_power_on_Port` gives `HeaterCoilPowerOnPort` (the owner is joined)."""
    parts = name[: -len(_PORT_ENDING)].split("_")
    owner = 0
    while owner < len(parts) and parts[owner][:1].isupper():
        owner += 1
    if owner == 0 or owner == len(parts):
        return name
    port = upper_camel("_".join(parts[owner:]))
    return "".join(parts[:owner]) + port + "Port"


def _is_name(token: str) -> bool:
    return token[0] not in "/\"':~"


def declared_usages(text: str) -> set[str]:
    """The names that start with a capital and are declared as a usage (`part Lamp {`)."""
    found: set[str] = set()
    previous = ""
    for match in _TOKEN.finditer(text):
        token = match[0]
        if _is_name(token) and previous in _USAGE_KEYWORDS and token[:1].isupper():
            found.add(token)
        if token[0] not in "/\"'":
            previous = token
    return found


def identifier(name: str, previous: str, usages: set[str]) -> str:
    """One name of the translation in the style of the originals."""
    if previous == "package":
        return upper_camel(name)
    if name[:1] == "_" and name[1:2] not in ("", "_"):
        return lower_first(name[1:])
    if name.endswith(_PORT_ENDING) and name[:1].isupper():
        return port_definition(name)
    if name in usages and previous not in _TYPE_SIGNS:
        return lower_first(name)
    if name[:1].isupper():
        return name  # a type: type names were never converted
    return lower_camel(name)


def segments(text: str) -> list[tuple[str, str, str]]:
    """The text as (kind, written, converted) pieces; `kind` is `gap` or `name`."""
    usages = declared_usages(text)
    pieces: list[tuple[str, str, str]] = []
    previous = ""
    position = 0
    for match in _TOKEN.finditer(text):
        pieces += _piece(text[position : match.start()], match[0], previous, usages)
        if match[0][0] not in "/\"'":
            previous = match[0]
        position = match.end()
    return pieces + _piece(text[position:], "", previous, usages)


def _piece(
    gap: str, token: str, previous: str, usages: set[str]
) -> list[tuple[str, str, str]]:
    """The pieces for the text before a token and for the token itself."""
    pieces = [("gap", gap, gap)] if gap else []
    if not token:
        return pieces
    if _is_name(token):
        return [*pieces, ("name", token, identifier(token, previous, usages))]
    return [*pieces, ("gap", token, token)]


def to_original_style(text: str) -> str:
    """The SysML text with its names converted from the written form to the originals'."""
    return "".join(converted for _, _, converted in segments(text))


def main(arguments: list[str]) -> int:
    if len(arguments) != 1:
        print("usage: model_names.py <translation.sysml>", file=sys.stderr)
        return 2
    sys.stdout.write(to_original_style(Path(arguments[0]).read_text("utf-8")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
