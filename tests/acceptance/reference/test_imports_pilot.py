"""The real pilot and the container on files that import each other (stage 4).

An unavailable pilot or container fails the check, it is not skipped (TR-IMP-006).
"""

import io
import shutil
import subprocess
from pathlib import Path

import pytest
from tests.helpers.import_models import GOLDEN, PAIR, REDEFINED, run, translate_set

from snakeoil.refcheck.cli import main as refcheck
from snakeoil.refcheck.constants import IMAGE


def sources(case: str) -> tuple[dict[str, str], str]:
    """The files of a case and the one that is translated."""
    if case == "redefined":
        return REDEFINED, "top"
    return {p.stem: p.read_text("utf-8") for p in PAIR.glob("*.pyoil")}, "car"


def check(*arguments: str) -> tuple[int, str]:
    """Run the reference check with the real pilot."""
    out = io.StringIO()
    root = Path(__file__).resolve().parents[3]
    code = refcheck(["check", *arguments], root=root, stdout=out)
    return code, out.getvalue()


@pytest.mark.large
@pytest.mark.req("REQ-IMP-022")
def test_tc_imp_025_host_and_container(tmp_path: Path) -> None:
    """TC-IMP-025: the container writes the same bytes as the host.

    Example: car.sysml and engine.sysml of the example pair.
    """
    # Given the example pair, translated on the host
    ours = run(PAIR / "car.pyoil", tmp_path / "car.sysml")
    assert ours.code == 0, ours.err

    # When it is translated in the development container, which prints both results
    engine = shutil.which("podman") or shutil.which("docker")
    assert engine is not None, "no container engine found"
    root = Path(__file__).resolve().parents[3]
    label = ",z" if Path(engine).name == "podman" else ""
    script = (
        "python3.12 -m snakeoil translate /pair/car.pyoil -o /tmp/car.sysml >&2"
        " && cat /tmp/car.sysml /tmp/engine.sysml"
    )
    command = [engine, "run", "--rm", "--network=none"]
    command += ["-e", "PYTHONPATH=/src", "-e", "PYTHONDONTWRITEBYTECODE=1"]
    command += ["-v", f"{root / 'src'}:/src:ro{label}", "-v", f"{PAIR}:/pair:ro{label}"]
    done = subprocess.run(
        [*command, IMAGE, "sh", "-c", script], check=False, capture_output=True
    )

    # Then the bytes are equal
    assert done.returncode == 0, done.stderr.decode()
    names = ("car.sysml", "engine.sysml")
    assert done.stdout == b"".join((tmp_path / n).read_bytes() for n in names)


@pytest.mark.large
@pytest.mark.req("REQ-IMP-003", "REQ-IMP-019", "REQ-IMP-023")
@pytest.mark.parametrize("case", ["pair", "redefined"])
def test_tc_imp_026_the_real_pilot(tmp_path: Path, case: str) -> None:
    """TC-IMP-026: the results equal the golden files and are accepted together.

    Example: car.sysml and engine.sysml; car.sysml alone is rejected.
    """
    # Given a set of files with golden files written by hand
    files, named = sources(case)

    # When it is translated
    result = translate_set(tmp_path, files, named)
    assert result.code == 0, result.err

    # Then every result equals its golden file
    golden = {p.name: p.read_text("utf-8") for p in (GOLDEN / case).glob("*.sysml")}
    assert sorted(golden) == sorted(f"{name}.sysml" for name in files)
    assert result.results == golden

    # And the pilot accepts every file, when they are checked together
    paths = sorted(str(p) for p in (tmp_path / "out").iterdir())
    code, report = check("--together", *paths)
    assert code == 0, report
    assert report.count(": ACCEPTED") == len(files)

    # And it rejects the named file alone, so it does look at the imports
    alone, _ = check(str(tmp_path / "out" / f"{named}.sysml"))
    assert alone == 1
