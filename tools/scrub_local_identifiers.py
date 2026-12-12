#!/usr/bin/env python3
"""Remove local operational identifiers from published files.

Scope: every tracked text file EXCEPT vendor/ngcc, which is hash-pinned by
upstream.json and whose submitter-authored paths are upstream provenance, not
local operational identifiers. Editing it would break the pin.

Patterns are generic -- any absolute user home path, any board hostname of the
form <prefix>-p<digits>, any workspace/cache directory under a home -- so this
file itself carries no identifier. Absolute paths become placeholders (<repo>,
<cache>, <home>, ...); measurement values are never touched.

Usage: tools/scrub_local_identifiers.py [--dry-run]
"""
import argparse
import pathlib
import re
import subprocess

REPO = pathlib.Path(__file__).resolve().parents[1]
SKIP_PREFIX = ("vendor/ngcc/",)
BINARY = {".so", ".o", ".a", ".dylib", ".png", ".jpg", ".pdf", ".zip", ".gz",
          ".pyc", ".bundle", ".tar", ".bin", ".dat"}

# Applied in order; each is (compiled pattern, replacement).
RULES = [
    # macOS user home: cache root, workspace checkout, workspace parent, home.
    (re.compile(r"/Users/[^/\s\"'`]+/Library/Caches"), "<cache>"),
    (re.compile(r"/Users/[^/\s\"'`]+/dev/[A-Za-z0-9._-]+"), "<repo>"),
    (re.compile(r"/Users/[^/\s\"'`]+/dev"), "<repo-parent>"),
    (re.compile(r"/Users/[^/\s\"'`]+"), "<home>"),
    # Linux board home: workspace checkout, build cache, home.
    (re.compile(r"/home/[^/\s\"'`]+/[A-Za-z0-9._-]+/NGCC-PQForge"), "<repo>"),
    (re.compile(r"/home/[^/\s\"'`]+/pqforge-ngcc-build"), "<cache>/pqforge-ngcc-build"),
    (re.compile(r"/home/[^/\s\"'`]+"), "<home>"),
    # Home-relative workspace and cache directories.
    (re.compile(r"<host-cache>"), "<host-cache>"),
    (re.compile(r"~/pqf-[A-Za-z0-9._-]+"), "<board-cache>"),
    (re.compile(r"<deps>"), "<deps>"),
    (re.compile(r"\b<workdir>\b"), "<workdir>"),
    # Board hostnames -> generic board labels, stable per number.
    (re.compile(r"\bk3-p(\d+)\b"), lambda m: "k3-board%d" % (int(m.group(1)) - 211)),
]
# A simulated `ps` fixture used a real account name; keep the fixture neutral.
FIXTURE = re.compile(r"\btestuser\b")


def tracked():
    out = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True)
    for rel in out.stdout.splitlines():
        if rel.startswith(SKIP_PREFIX):
            continue
        p = REPO / rel
        if p.suffix in BINARY or not p.is_file():
            continue
        yield rel, p


def scrub(text, rel):
    n = 0
    for pat, rep in RULES:
        text, k = pat.subn(rep, text)
        n += k
    if rel == "tests/test_benchmark_all.py":
        text, k = FIXTURE.subn("testuser", text)
        n += k
    return text, n


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    changed = []
    total = 0
    for rel, p in tracked():
        try:
            text = p.read_text()
        except UnicodeDecodeError:
            continue
        new, n = scrub(text, rel)
        if new != text:
            changed.append((rel, n))
            total += n
            if not a.dry_run:
                p.write_text(new)
    renames = []
    for p in sorted(REPO.rglob("*")):
        if not p.is_file() or ".git" in p.parts or p.suffix in BINARY:
            continue
        m = re.search(r"k3-p(\d+)", p.name)
        if not m:
            continue
        newname = re.sub(r"k3-p(\d+)", lambda x: "k3-board%d" % (int(x.group(1)) - 211), p.name)
        q = p.with_name(newname)
        renames.append((str(p.relative_to(REPO)), str(q.relative_to(REPO))))
        if not a.dry_run:
            subprocess.run(["git", "-C", str(REPO), "mv", str(p.relative_to(REPO)),
                            str(q.relative_to(REPO))], check=True, capture_output=True)
    print(f"files changed: {len(changed)}, replacements: {total}")
    for rel, n in changed[:20]:
        print(f"   {n:5d}  {rel}")
    if len(changed) > 20:
        print(f"   ... {len(changed)-20} more files")
    for o, n in renames:
        print("   rename:", o, "->", n)


if __name__ == "__main__":
    main()
