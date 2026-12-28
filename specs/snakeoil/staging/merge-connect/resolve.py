import re, sys
from pathlib import Path
HUNK = re.compile(r"^<<<<<<< [^\n]*\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]*\n", re.S | re.M)
def both(m):
    ours, theirs = m[1], m[2]
    rows = re.findall(r"^\| (\d+) \|", theirs, re.M)
    if rows and re.match(r"\| \d+ \|", ours):  # numbered group tables: ours follows theirs
        last = int(rows[-1])
        out = []
        for line in ours.splitlines(True):
            last += 1
            out.append(re.sub(r"^\| \d+ \|", f"| {last} |", line))
        return theirs + "".join(out)
    if ours.startswith(("\n## T-", "## Tasks", "### ")):  # records: parent first
        return theirs.rstrip("\n") + "\n\n" + ours.strip("\n") + "\n"
    if not ours.endswith("\n\n") and theirs.startswith("##"):
        ours += "\n"
    return ours + theirs
for name in sys.argv[1:]:
    p = Path(name); s, n = HUNK.subn(both, p.read_text()); p.write_text(s); print(name, n)
