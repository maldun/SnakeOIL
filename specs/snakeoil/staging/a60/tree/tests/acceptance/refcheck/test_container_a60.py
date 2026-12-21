# SPDX-License-Identifier: MPL-2.0
"""A-60: the container of the reference check has no network and no extra rights (REQ-CHK-015).

The option names come from the documents of the engines (`podman-run`, `docker run`), not from a
run of the code under test; a command that lacks one of them is reported (TR-A60-001).
"""

import shutil
import subprocess
from pathlib import Path

import pytest

from snakeoil.refcheck import runner as runner_module
from snakeoil.refcheck.constants import IMAGE
from snakeoil.refcheck.runner import ContainerRunner

OPTIONS = (
    ("--network", "none"),
    ("--cap-drop", "all"),
    ("--security-opt", "no-new-privileges"),
    ("--read-only",),
    ("--tmpfs", "/tmp"),
)


def command_problems(command: list[str], pilot_writable: bool) -> list[str]:
    """What a container command lacks: an option before the image name, or a mount that is open."""
    problems: list[str] = []
    head = command[: command.index(IMAGE)]
    for option in OPTIONS:
        found = any(
            tuple(head[i : i + len(option)]) == option for i in range(len(head))
        )
        if not found:
            problems.append(f"missing {' '.join(option)}")
    mounts = [command[i + 1] for i, word in enumerate(command) if word == "-v"]
    pilot = [m for m in mounts if ":/pilot" in m]
    writable = [m for m in pilot if ",ro" not in m and ":ro" not in m]
    if bool(writable) != pilot_writable:
        problems.append(f"pilot mount: {pilot}")
    return problems


def _recorded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> list[list[str]]:
    """The engine calls of a first check (compile) and of a second one."""
    pilot = tmp_path / "third_party" / "pilot" / "T1"
    (pilot / "sysml").mkdir(parents=True)
    (pilot / "sysml" / "kernel-all.jar").write_text("")
    model = tmp_path / "a.sysml"
    model.write_text("package A {}\n")
    calls: list[list[str]] = []

    def fake_run(command: list[str], **_: object) -> subprocess.CompletedProcess[str]:
        calls.append(command)
        if "javac" in command:
            (pilot / "classes").mkdir(exist_ok=True)
            (pilot / "classes" / "Check.class").write_text("")
        return subprocess.CompletedProcess(command, 0, "== a -> ACCEPTED\n", "")

    monkeypatch.setattr(runner_module.shutil, "which", lambda name: f"/usr/bin/{name}")
    monkeypatch.setattr(runner_module.subprocess, "run", fake_run)
    ContainerRunner(tmp_path).run(model, "T1")
    return calls


@pytest.mark.req("REQ-CHK-015")
def test_tc_chk_015_every_container_command_has_the_five_options(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """TC-CHK-015: compile and check start with no network, no capabilities and a read-only root.

    Example: `podman run --rm --network none --cap-drop all ... snakeoil-dev java ...`.
    """
    # Given a project with a pilot that is not compiled yet, and a recorded engine
    # When the runner checks one file
    compile_step, check_step = _recorded(tmp_path, monkeypatch)
    # Then the compile step has the options and may write the pilot folder
    assert command_problems(compile_step, pilot_writable=True) == []
    # And the check has the options and mounts the pilot read-only
    assert command_problems(check_step, pilot_writable=False) == []


@pytest.mark.req("REQ-CHK-015")
def test_tc_chk_015_a_command_without_an_option_or_with_an_open_mount_is_reported() -> (
    None
):
    """TC-CHK-015: the check can fail (TR-A60-001)."""
    # Given a good command, and the same without `--network none`
    good = [
        "podman", "run", "--rm", "--network", "none", "--cap-drop", "all",
        "--security-opt", "no-new-privileges", "--read-only", "--tmpfs", "/tmp",
        "-v", "/p:/pilot:ro,z", IMAGE, "java",
    ]  # fmt: skip
    without = [*good[:3], *good[5:]]
    # When they are checked
    # Then the good one passes and the other is reported
    assert command_problems(good, pilot_writable=False) == []
    assert command_problems(without, pilot_writable=False) == ["missing --network none"]
    # And a check that mounts the pilot writable is reported
    assert command_problems(good, pilot_writable=True) == [
        "pilot mount: ['/p:/pilot:ro,z']"
    ]


@pytest.mark.large
@pytest.mark.req("REQ-CHK-015")
def test_tc_chk_016_a_container_started_by_the_runner_has_no_network_and_a_read_only_root(
    tmp_path: Path,
) -> None:
    """TC-CHK-016: from inside, no connection, no write to `/`, a write to `/tmp`."""
    # Given the real engine and the image of the development environment
    engine = shutil.which("podman") or shutil.which("docker")
    assert engine is not None, "no container engine found"
    probe = (
        "timeout 5 bash -c 'exec 3<>/dev/tcp/1.1.1.1/53' 2>/dev/null"
        " && echo network-open || echo network-closed;"
        " touch /probe 2>/dev/null && echo root-writable || echo root-read-only;"
        " touch /tmp/probe 2>/dev/null && echo tmp-writable || echo tmp-read-only"
    )
    # When a command is started the way the runner starts its commands
    out = ContainerRunner(tmp_path)._container(engine, [], "bash", "-c", probe)
    # Then the network is closed, the root is read-only and /tmp can be written
    lines = out.split()
    assert "network-closed" in lines and "network-open" not in lines, out
    assert "root-read-only" in lines and "root-writable" not in lines, out
    assert "tmp-writable" in lines, out
