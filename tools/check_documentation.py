#!/usr/bin/env python3
"""Check repository Markdown pairs, local file links and heading anchors."""
import argparse
from collections import Counter
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]*\]\((<[^>\n]+>|[^)\n]+)\)")
REFERENCE = re.compile(r"^\s{0,3}\[([^\]\n]+)\]:\s*(<[^>\n]+>|\S+)", re.M)
HTML_LINK = re.compile(r"<(?:a|img|source)\b[^>]*?\b(?:href|src)=['\"]([^'\"]+)['\"]",
                       re.I)


def without_code(text):
    """Mask literals without changing line numbers or Markdown link labels."""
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


def heading_anchors(text):
    # Restore inline-code heading text, keeping fenced example headings masked.
    original_lines = text.splitlines()
    clean_lines = without_code(text).splitlines()
    titles = [re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", original)[1]
              for original, clean in zip(original_lines, clean_lines)
              if re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", clean)]
    counts, anchors = Counter(), set()
    for title in titles:
        title = re.sub(r"<[^>]*>", "", title).lower().strip()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        anchors.add(slug + (f"-{counts[slug]}" if counts[slug] else ""))
        counts[slug] += 1
    anchors.update(re.findall(r'\b(?:id|name)=["\']([^"\']+)["\']',
                              without_code(text)))
    return anchors


def link_targets(text):
    clean = without_code(text)
    definitions = {m[1].strip().casefold(): m[2] for m in REFERENCE.finditer(clean)}
    for match in LINK.finditer(clean):
        raw = match[1].strip()
        if raw.startswith("<"):
            raw = raw[1:raw.index(">")]
        else:
            raw = re.sub(r'\s+["\'].*$', "", raw)
        yield clean[:match.start()].count("\n") + 1, raw
    for match in re.finditer(r"(?<![\w\]])!?\[([^\]\n]+)\]\[([^\]\n]*)\]", clean):
        key = (match[2] or match[1]).strip().casefold()
        yield clean[:match.start()].count("\n") + 1, definitions.get(key, "UNDEFINED:" + key)
    for match in REFERENCE.finditer(clean):
        yield clean[:match.start()].count("\n") + 1, match[2].strip("<>")
    for match in HTML_LINK.finditer(clean):
        yield clean[:match.start()].count("\n") + 1, match[1]


def markdown_files(root):
    paths = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z"],
        text=True).split("\0")
    return sorted({root / path for path in paths
                   if path.endswith(".md") and (root / path).is_file()})


def language(path, root):
    relative = path.relative_to(root)
    if relative.parts[0] == "docs":
        return relative.parts[1] if relative.parts[1] in ("zh", "en") else None
    return "en" if path.stem.endswith("-en") else "zh"


def check(root=ROOT, documents=None):
    root = Path(root).resolve()
    documents = markdown_files(root) if documents is None else list(documents)
    errors, links, anchor_cache = [], 0, {}
    for path in documents:
        path = Path(path).resolve()
        relative = path.relative_to(root)
        text = path.read_text(encoding="utf-8")
        if path.is_relative_to(root / "docs"):
            if relative.parts[1] in ("zh", "en"):
                locale = relative.parts[1]
                counterpart = root / "docs" / ("en" if locale == "zh" else "zh") / Path(*relative.parts[2:])
            else:
                counterpart = None
        else:
            english = path.stem.endswith("-en")
            counterpart = path.with_name(path.stem.removesuffix("-en") +
                                         ("" if english else "-en") + ".md")
        if counterpart is not None and not counterpart.is_file():
            errors.append(f"{relative}: missing language pair {counterpart.relative_to(root)}")
        has_language_link = False
        for line, raw in link_targets(text):
            links += 1
            if raw.startswith("UNDEFINED:"):
                errors.append(f"{relative}:{line}: undefined reference {raw[10:]}")
                continue
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc:
                continue  # External URLs are not fetched by the offline check.
            target = unquote(parsed.path)
            destination = (path.parent / target).resolve() if target else path.resolve()
            if not destination.is_relative_to(root):
                errors.append(f"{relative}:{line}: link escapes repository: {raw}")
            elif not destination.exists():
                errors.append(f"{relative}:{line}: missing file or directory: {raw}")
            elif destination.suffix == ".md":
                if counterpart is not None and destination == counterpart.resolve():
                    has_language_link = True
                elif (language(path, root) and language(destination, root)
                      and language(path, root) != language(destination, root)):
                    errors.append(f"{relative}:{line}: wrong documentation language: {raw}")
                if parsed.fragment:
                    if destination not in anchor_cache:
                        anchor_cache[destination] = heading_anchors(destination.read_text(encoding="utf-8"))
                    fragment = unquote(parsed.fragment)
                    if fragment not in anchor_cache[destination]:
                        errors.append(f"{relative}:{line}: missing heading: {raw}")
        if counterpart is not None and counterpart.is_file() and not has_language_link:
            errors.append(f"{relative}: missing language switch to {counterpart.name}")
    return len(documents), links, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    documents, links, errors = check(args.root)
    if errors:
        print("\n".join(errors))
        parser.exit(1, f"Documentation check failed: {len(errors)} errors\n")
    print(f"Documentation check passed: {documents} Markdown files, {links} local/external links")


if __name__ == "__main__":
    main()
