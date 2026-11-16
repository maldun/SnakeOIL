# SPDX-License-Identifier: LGPL-3.0-or-later
"""Names in the SysML text: camel case and quoting (REQ-SWR-007, SWR-013, SWR-014)."""

import re

from snakeoil.writer.keywords import SYSML_KEYWORDS

PLAIN_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
# Underscores between two letters or digits are removed, the next character is capitalized.
SEPARATOR = re.compile(r"(?<=[^\W_])_+([^\W_])")


def camel(name: str) -> str:
    """`max_safe` gives `maxSafe`, `a__b` gives `aB`; other underscores stay."""
    return SEPARATOR.sub(lambda match: match.group(1).upper(), name)


def lower_camel(name: str) -> str:
    """Camel case with a lower-case first letter if an underscore was removed."""
    result = camel(name)
    return result[:1].lower() + result[1:] if result != name else name


def upper_camel(name: str) -> str:
    """Camel case with an upper-case first letter: `thermostat_structure`."""
    result = camel(name)
    return result[:1].upper() + result[1:]


def quote(name: str) -> str:
    """The name as SysML text: in single quotes if it is no plain name."""
    if name in SYSML_KEYWORDS or not PLAIN_NAME.fullmatch(name):
        escaped = name.replace("\\", "\\\\").replace("'", "\\'")
        return f"'{escaped}'"
    return name


def literal(value: float | str | bool) -> str:
    """A default value as a SysML literal."""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return repr(value)
