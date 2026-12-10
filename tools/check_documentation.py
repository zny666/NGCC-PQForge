#!/usr/bin/env python3
"""Check repository Markdown file and heading links using only the standard library."""
import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>\n]+>|[^)\n]+)\)")
REFERENCE = re.compile(r"^\s{0,3}\[([^\]\n]+)\]:\s*(<[^>\n]+>|\S+)", re.M)
HTML_LINK = re.compile(r"<(?:a|img|source)\b[^>]*?\b(?:href|src)=['\"]([^'\"]+)['\"]", re.I)


def without_code(text):
    lines, fence = [], None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if marker and fence is None:
            fence = marker[1]
            lines.append("\n" if line.endswith("\n") else "")
        elif fence is not None:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = None
            lines.append("\n" if line.endswith("\n") else "")
        elif line.startswith(("    ", "\t")):
            lines.append("\n" if line.endswith("\n") else "")
        else:
            lines.append(line)
    return re.sub(r"(?<!`)(`+)(?!`)(.*?)\1(?!`)",
                  lambda m: re.sub(r"[^\n]", " ", m[0]), "".join(lines), flags=re.S)


def link_targets(text):
    clean = without_code(text)
    definitions = {m[1].strip().casefold(): m[2] for m in REFERENCE.finditer(clean)}
    for match in LINK.finditer(clean):
        raw = match[1].strip()
        raw = raw[1:raw.index(">")] if raw.startswith("<") else re.sub(r'\s+["\'].*$', "", raw)
        yield clean[:match.start()].count("\n") + 1, raw
    for match in re.finditer(r"(?<![\w\]])!?\[([^\]\n]+)\]\[([^\]\n]*)\]", clean):
        key = (match[2] or match[1]).strip().casefold()
        yield clean[:match.start()].count("\n") + 1, definitions.get(key, "UNDEFINED:" + key)
    for match in REFERENCE.finditer(clean):
        yield clean[:match.start()].count("\n") + 1, match[2].strip("<>")
    for match in HTML_LINK.finditer(clean):
        yield clean[:match.start()].count("\n") + 1, match[1]


def markdown_files(root):
    process = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
                             capture_output=True, text=True)
    if process.returncode:
        return sorted(root.rglob("*.md"))
    return sorted({root / name for name in process.stdout.split("\0")
                   if name.endswith(".md") and (root / name).is_file()})


def language(path, root):
    relative = path.relative_to(root)
    if relative.parts[0] == "docs":
        return relative.parts[1] if len(relative.parts) > 1 and relative.parts[1] in ("zh", "en") else None
    return "en" if path.stem.endswith("-en") else "zh"


def counterpart(name):
    path = PurePosixPath(name)
    if path.parts[0] == "docs":
        if len(path.parts) > 2 and path.parts[1] in ("zh", "en"):
            return str(PurePosixPath("docs", "en" if path.parts[1] == "zh" else "zh", *path.parts[2:]))
        return None
    english = path.stem.endswith("-en")
    return str(path.with_name(path.stem.removesuffix("-en") + ("" if english else "-en") + ".md"))


def large_tables(text, max_rows=20, max_columns=8):
    def separator(line):
        return "|" in line and "-" in line and bool(re.fullmatch(r"[\s|:\-]+", line))
    lines = without_code(text).splitlines()
    result, index = [], 0
    while index + 1 < len(lines):
        if not lines[index].lstrip().startswith("|") or not separator(lines[index + 1]):
            index += 1
            continue
        start, columns = index, lines[index].count("|") - 1
        index += 2
        rows = 0
        while index < len(lines) and lines[index].lstrip().startswith("|"):
            if index + 1 < len(lines) and separator(lines[index + 1]):
                break
            rows += 1
            index += 1
        if rows > max_rows or columns > max_columns:
            result.append({"line": start + 1, "rows": rows, "columns": columns})
    return result


def anchors(text):
    result, seen = set(), Counter()
    text = re.sub(r"```.*?```|~~~.*?~~~", "", text, flags=re.S)
    for line in text.splitlines():
        match = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        heading = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", match.group(1))
        heading = re.sub(r"<[^>]+>", "", heading).lower()
        slug = re.sub(r"[^\w\s-]", "", heading).replace(" ", "-")
        duplicate = seen[slug]
        seen[slug] += 1
        result.add(slug + (f"-{duplicate}" if duplicate else ""))
    result.update(re.findall(r'<a\s+(?:[^>]*?\s)?(?:id|name)=["\']([^"\']+)["\']', text))
    return result


heading_anchors = anchors


def check_publication(root, baseline=None, tracked=None):
    files = {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}
    if baseline:
        for p in baseline.rglob("*"):
            if p.is_file():
                files.setdefault(p.relative_to(baseline).as_posix(), p)
    catalog = set(files)
    if tracked:
        catalog.update(r["path"] for r in json.loads(tracked.read_text())["tree"])
    directories = {str(parent) for name in catalog for parent in PurePosixPath(name).parents}
    errors, checked, heading_checks, documents, table_violations = [], 0, 0, 0, []
    for name, path in sorted(files.items()):
        if not name.endswith(".md"):
            continue
        if name.startswith("vendor/") and name not in ("vendor/README.md", "vendor/README-en.md",
                                                      "vendor/CANDIDATES.md", "vendor/CANDIDATES-en.md"):
            continue
        documents += 1
        text = path.read_text()
        pair = counterpart(name)
        switched = False
        if pair and pair not in files:
            errors.append({"file": name, "target": pair, "error": "missing_language_pair"})
        for violation in large_tables(text):
            table_violations.append({"file": name, **violation})
            errors.append({"file": name, "error": "large_table", **violation})
        for line, target in link_targets(text):
            if target.startswith("UNDEFINED:"):
                errors.append({"file": name, "line": line, "target": target, "error": "undefined_reference"})
                continue
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            relative = unquote(url.path)
            destination = posixpath.normpath(posixpath.join(posixpath.dirname(name), relative)) if relative else name
            checked += 1
            if destination not in catalog and destination not in directories:
                errors.append({"file": name, "target": target, "error": "missing_path"})
                continue
            if pair and destination == pair:
                switched = True
            elif destination.endswith(".md"):
                a, b = language(Path(name), Path(".")), language(Path(destination), Path("."))
                if a and b and a != b:
                    errors.append({"file": name, "line": line, "target": target, "error": "wrong_language"})
            if url.fragment and destination.endswith(".md") and destination in files:
                heading_checks += 1
                if unquote(url.fragment) not in anchors(files[destination].read_text()):
                    errors.append({"file": name, "target": target, "error": "missing_heading"})
        if pair and pair in files and not switched:
            errors.append({"file": name, "target": pair, "error": "missing_language_switch"})
    return {"status": "passed" if not errors else "failed", "documents": documents,
            "local_links": checked, "heading_links": heading_checks,
            "table_limits": {"max_data_rows": 20, "max_columns": 8},
            "large_tables": table_violations, "errors": errors}


def check(root=ROOT, documents=None):
    """Preserve the original checker API used by repository regression tests."""
    root = Path(root).resolve()
    documents = markdown_files(root) if documents is None else list(documents)
    errors, links = [], 0
    for path in documents:
        path = Path(path).resolve()
        name = path.relative_to(root)
        text = path.read_text()
        pair = counterpart(name.as_posix())
        peer = root / pair if pair else None
        switched = False
        if peer and not peer.is_file():
            errors.append(f"{name}: missing language pair {pair}")
        for line, raw in link_targets(text):
            links += 1
            if raw.startswith("UNDEFINED:"):
                errors.append(f"{name}:{line}: undefined reference {raw[10:]}")
                continue
            url = urlsplit(raw)
            if url.scheme or url.netloc:
                continue
            destination = (path.parent / unquote(url.path)).resolve() if url.path else path
            if not destination.is_relative_to(root):
                errors.append(f"{name}:{line}: link escapes repository: {raw}")
            elif not destination.exists():
                errors.append(f"{name}:{line}: missing file or directory: {raw}")
            elif destination.suffix == ".md":
                if peer and destination == peer:
                    switched = True
                elif language(path, root) and language(destination, root) and language(path, root) != language(destination, root):
                    errors.append(f"{name}:{line}: wrong documentation language: {raw}")
                if url.fragment and unquote(url.fragment) not in heading_anchors(destination.read_text()):
                    errors.append(f"{name}:{line}: missing heading: {raw}")
        if peer and peer.is_file() and not switched:
            errors.append(f"{name}: missing language switch to {peer.name}")
        for violation in large_tables(text):
            errors.append(f"{name}:{violation['line']}: large table: {violation['rows']} rows / {violation['columns']} columns")
    return len(documents), links, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", "--root", type=Path, default=ROOT)
    parser.add_argument("--baseline-root", type=Path)
    parser.add_argument("--tracked-files", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = check_publication(args.source_root, args.baseline_root, args.tracked_files)
    if args.output:
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(bool(result["errors"]))


if __name__ == "__main__":
    main()
