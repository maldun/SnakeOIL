"""Install the red tests of G-BEHAVIOR.DEMAND into the protected tests/acceptance."""

import hashlib
import sys
from pathlib import Path

SOURCE = Path(__file__).parent / "files"
# SHA-256 of each changed file as it was when this change was staged
BEFORE = {
    "tests/acceptance/reader/test_example_runs_a66.py": "6d0b5c7ae683d1d0531236d6cbb11f49123d37dffe526e39f05c4b164e0b213b",
    "tests/acceptance/reader/test_read_requirements.py": "8dadaccacd78910fbfe2d6675bf267be95cfae55cc143c78d01cae6a24350a51",
    "tests/acceptance/reader/test_read_requirements_a24.py": "5d8f44cd6c4da24d27982ffedd4718256416ac68463dfc6a525b7866e16c7215",
    "tests/acceptance/reader/test_read_structure_a23.py": "1ebb915471bd4b8458b3133ebdad7a4ee93bc9f84603a9350c9bab82843a0c9c",
    "tests/acceptance/reader/test_requirement_a06.py": "a09aaa7f153858c1927b1d7e9589599d4b6a2be32579047650d9cce4c5369fce",
    "tests/acceptance/reader/test_requirement_a07.py": "e34929a84e25e1d5ef28792c8dde10d62d3fb2fe6e96dfe9133d9bada8365d09",
    "tests/acceptance/reader/test_requirement_a09.py": "ef05be60a7e83ece0a4d1b1e5d370dd589dbd90c350cc9bfd35d0b288f251ea2",
}


def main() -> None:
    """Check every target first, then write; a second run changes nothing."""
    if not Path("specs/snakeoil/test-spec.md").is_file():
        sys.exit("run from the repository root")
    pending = []
    for source in sorted(SOURCE.rglob("*.py")):
        target = source.relative_to(SOURCE)
        new = source.read_bytes()
        old = target.read_bytes() if target.exists() else None
        if old == new:
            continue
        expected = BEFORE.get(target.as_posix())
        found = None if old is None else hashlib.sha256(old).hexdigest()
        if found != expected:
            sys.exit(f"nothing installed: {target} is not the file this was staged for")
        pending.append((target, new))
    for target, new in pending:
        target.write_bytes(new)
        print(f"installed: {target}")
    print(f"{len(pending)} file(s) written" if pending else "already installed")


main()
