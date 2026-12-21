"""The container command of the real runner mounts only what it needs.

Mounting the whole project folder with the private label `:Z` made overlapping
runs fail (see test_runner_concurrency.py). Shared label `z`, nothing else.
"""

import subprocess
from pathlib import Path

import pytest

from snakeoil.refcheck import runner as runner_module
from snakeoil.refcheck.runner import ContainerRunner


@pytest.mark.req("REQ-CHK-001")
def test_check_mounts_only_the_pilot_and_a_copy_of_the_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The check command mounts the pilot folder and a temp copy, both with `z`.

    Example: no `-v <project>:/work`, no `:Z`.
    """
    # Given a project with a cached pilot and a model file, and a recorded engine call
    pilot = tmp_path / "third_party" / "pilot" / "T1"
    (pilot / "sysml").mkdir(parents=True)
    (pilot / "sysml" / "kernel-all.jar").write_text("")
    (pilot / "classes").mkdir()
    (pilot / "classes" / "Check.class").write_text("")
    model = tmp_path / "a.sysml"
    model.write_text("package A {}\n")
    calls: list[list[str]] = []

    def fake_run(command: list[str], **_: object) -> subprocess.CompletedProcess[str]:
        calls.append(command)
        return subprocess.CompletedProcess(command, 0, "== a -> ACCEPTED\n", "")

    monkeypatch.setattr(runner_module.shutil, "which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(runner_module.subprocess, "run", fake_run)

    # When the runner checks the file
    ContainerRunner(tmp_path).run(model, "T1")

    # Then one engine call was made, with exactly two mounts and the shared label
    (command,) = calls
    mounts = [command[i + 1] for i, word in enumerate(command) if word == "-v"]
    assert len(mounts) == 2
    assert all(m.endswith((",z", ":z")) for m in mounts), mounts
    assert not any(":Z" in m for m in mounts)
    # And the project folder itself is not mounted
    assert not any(m.startswith(f"{tmp_path}:") for m in mounts)
    assert any(m.startswith(f"{pilot}:") for m in mounts)
