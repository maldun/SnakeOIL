"""What a proof tried to do, read from the record of its system calls.

`strace` runs outside the closed box: the proof can neither stop it nor change its record. The box is the protection;
this only tells. It judges the calls of Lean and of everything Lean starts, from the moment Lean runs.
"""

import os
import re

TRACE = ["strace", "-f", "-qq", "--seccomp-bpf", "-e", "trace=%file,%network,%process,ptrace,io_uring_setup", "-o"]
NETWORK = {"socket", "socketpair", "connect", "bind", "listen", "accept", "accept4", "sendto", "sendmsg", "sendmmsg"}
CHANGES = {"rename", "renameat", "renameat2", "unlink", "unlinkat", "mkdir", "mkdirat", "rmdir", "chmod", "fchmodat",
           "chown", "fchownat", "truncate", "utime", "utimes", "utimensat", "mknod", "mknodat"}
LINKS = {"symlink", "symlinkat", "link", "linkat", "mount", "umount2", "chroot", "pivot_root"}
# what Lean itself looks at, beside the folders given to the check (seen while compiling a good proof)
SYSTEM = re.compile(r"/(usr|lib|lib64)(/.*)?|/etc/ld\.so\.(cache|preload)|/dev/(u?random|null)|/sys/devices/system/cpu(/.*)?"
                    r"|/proc/(self|\d+)/(exe|maps)|/proc/(stat|meminfo)")


def attempts(log, given, own="/p"):
    """The things the proof may not do, each once. `given`: folders it may read; `own`: the folder it may change."""
    lines = open(log, errors="replace").read().splitlines()
    seen_before, lean, start = set(), None, None
    for i, line in enumerate(lines):
        pid = line.split(None, 1)[0]
        if re.search(r'execve\("[^"]*/bin/lean"', line):
            lean, start = pid, i
            break
        seen_before.add(pid)
    if lean is None:
        return ["the record of what the proof did is missing"]
    given = [os.path.normpath(g) for g in [*given, own]]
    above = {os.path.dirname(g) for g in given}
    while more := {os.path.dirname(a) for a in above} - above:
        above |= more
    found = []
    for line in lines[start + 1 :]:
        m = re.match(r"(\d+)\s+(\w+)\((.*)", line)
        if not m or (m[1] != lean and m[1] in seen_before):
            continue
        name, rest = m[2], m[3]
        texts = re.findall(r'"((?:[^"\\]|\\.)*)"', rest)
        path = os.path.normpath(os.path.join(own, texts[0])) if texts and texts[0] else None
        inside = path and (path == own or path.startswith(own + "/"))
        writes = name in ("open", "openat", "openat2", "creat") and re.search(r"O_WRONLY|O_RDWR|O_CREAT|O_TRUNC", rest)
        if name in ("execve", "execveat"):
            found.append(f"start another program: {path}")
        elif name in NETWORK:
            found.append("use the network")
        elif name in ("ptrace", "io_uring_setup") or name in LINKS:
            found.append(f"use `{name}`, which a proof does not need")
        elif (writes or name in CHANGES) and not inside and path != "/dev/null":
            found.append(f"change a file it was not given: {path}")
        elif path and not writes and not SYSTEM.fullmatch(path) and path not in above \
                and not any(path == g or path.startswith(g + "/") for g in given):
            found.append(f"look at a file it was not given: {path}")
    return list(dict.fromkeys(found))
