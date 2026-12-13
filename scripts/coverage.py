#!/usr/bin/env python3
"""Lean coverage audit for CLAIMS.md.

Counts the claims of CLAIMS.md that carry a Lean component, and checks every such
claim against two sources of truth:

  * a `-- Claims: Cnn, ...` anchor line in a .lean file under lean/ (this repository), or
  * a row of the "Other repositories" table in LEAN_COVERAGE.md (Lean held elsewhere).

A claim "has a Lean component" if its row in CLAIMS.md mentions LEAN in any column.
An anchor names a claim; it does not mean the whole claim is formalised (the anchor
line and LEAN_COVERAGE.md say which part is). Run from the repository root:

    python3 scripts/coverage.py

Standard library only. Exit status 1 if any claim tagged LEAN has neither an anchor
nor an external row, or an anchor names a claim that does not exist.
"""
import glob
import re
import sys

claims = {}
for line in open("CLAIMS.md", encoding="utf-8"):
    m = re.match(r"^\| (C\d+) \|", line)
    if m:
        claims[m.group(1)] = "LEAN" in line

anchors = {}
for path in sorted(glob.glob("lean/**/*.lean", recursive=True)):
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^-- Claims: (.*)", line)
        if m:
            for cid in re.findall(r"\bC\d+\b", m.group(1)):
                anchors.setdefault(cid, []).append(path)

external = set()
text = open("LEAN_COVERAGE.md", encoding="utf-8").read()
if "## Other repositories" in text:
    section = text.split("## Other repositories", 1)[1].split("\n## ", 1)[0]
    for line in section.splitlines():
        m = re.match(r"^\| ([^|]*)\|", line)
        if m:
            first = re.sub(r"\(.*?\)", "", m.group(1))
            external.update(re.findall(r"\bC\d+\b", first))

tagged = {c for c, t in claims.items() if t}
covered = set(anchors) | external
missing = sorted(tagged - covered, key=lambda c: int(c[1:]))
unknown = sorted(set(anchors) - set(claims), key=lambda c: int(c[1:]))
untagged = sorted((covered & set(claims)) - tagged, key=lambda c: int(c[1:]))

key = lambda c: int(c[1:])
print(f"{len(claims)} claims in CLAIMS.md; {len(covered & set(claims))} have a Lean component "
      f"({len(set(anchors) & set(claims))} anchored in lean/, {len(external & set(claims))} in other repositories).")
for c in sorted(set(anchors) & set(claims), key=key):
    print(f"  {c}: {', '.join(anchors[c])}")
for c in sorted(external & set(claims), key=key):
    print(f"  {c}: other repository (LEAN_COVERAGE.md)")
if untagged:
    print("Covered but the CLAIMS.md row does not mention LEAN:", ", ".join(untagged))
if missing:
    print("Tagged LEAN in CLAIMS.md but no anchor or external row:", ", ".join(missing))
if unknown:
    print("Anchors naming no claim:", ", ".join(unknown))
sys.exit(1 if (missing or unknown) else 0)
