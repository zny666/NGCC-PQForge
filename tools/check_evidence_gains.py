#!/usr/bin/env python3
"""Verify every authoritative evidence-page end-to-end cell against the CSVs.

Companion to sync_evidence_gains.py: that tool writes the numbers, this one checks
them, so documentation drift cannot silently return. Tables reporting an
incremental gain over a previously adopted implementation, component
microbenchmarks and historical round values are excluded by header role.

Exit status is nonzero if any cell disagrees.
"""
import collections
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from sync_evidence_gains import ALIASES, TARGETS, gains, roles, cells, is_table_header, table_end, match_param

REPO = pathlib.Path(__file__).resolve().parents[1]
TOL = 0.006


def main():
    checked = bad = 0
    problems = []
    for reftarget, optdir in TARGETS:
        g = gains(REPO, optdir, reftarget)
        ev = REPO / "benchmarks" / optdir / "evidence"
        for page in sorted(ev.glob("*/README*.md")):
            cid = page.parent.name
            if cid not in g:
                continue
            lookup = {p: (v, n) for p, v, n in g[cid]}
            lines = page.read_text().splitlines()
            i = 0
            while i < len(lines):
                if not is_table_header(lines, i):
                    i += 1
                    continue
                head = cells(lines[i])
                role = roles(head)
                j = table_end(lines, i)
                if "e2e" in role and "median" not in role and "reduction" not in role:
                    pairs = []
                    for k, r in enumerate(role):
                        if r == "param":
                            e = next((t for t in range(k + 1, len(role)) if role[t] == "e2e"), None)
                            if e is not None:
                                pairs.append((k, e))
                    scol = next((k for k, h in enumerate(head)
                                 if re.fullmatch(r"Status|状态", h.strip())), None)
                    for line in lines[i + 2:j]:
                        c = cells(line)
                        if len(c) != len(head):
                            continue
                        for pcol, ecol in pairs:
                            p = match_param(c[pcol], lookup)
                            if p is None:
                                continue
                            m = re.search(r"(\d+(?:\.\d+)?)", c[ecol])
                            if not m:
                                continue
                            checked += 1
                            want = lookup[p][0]
                            got = float(m.group(1))
                            if abs(got - want) > max(0.005, TOL * want):
                                bad += 1
                                problems.append(f"{optdir}/{cid}/{page.name} {p}: page {got} vs csv {want:.2f}")
                            if scol is not None:
                                exp = "target" if want >= 3.5 else "pass" if want >= 2.5 else "below_target"
                                if c[scol] != exp:
                                    bad += 1
                                    problems.append(f"{optdir}/{cid}/{page.name} {p}: status {c[scol]} expected {exp}")
                i = j
    print(f"authoritative end-to-end cells checked: {checked}, disagreeing: {bad}")
    for p in problems[:40]:
        print("  ", p)
    if len(problems) > 40:
        print(f"   ... {len(problems) - 40} more")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
