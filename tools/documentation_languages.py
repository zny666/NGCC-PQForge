"""Write paired Chinese/English Markdown without changing measurement data."""
from pathlib import Path
import re


def english_links(text):
    """Select the English sibling for local Markdown links."""
    def replace(match):
        target = match.group(1)
        if "://" in target or target.startswith(("mailto:", "#")):
            return match.group(0)
        path, separator, anchor = target.partition("#")
        if "/docs/zh/" in path or path.startswith("docs/zh/"):
            path = path.replace("docs/zh/", "docs/en/")
        elif path.endswith(".md") and not path.endswith("-en.md") and "docs/" not in path:
            path = path[:-3] + "-en.md"
        return "](" + path + (separator + anchor if separator else "") + ")"
    return re.sub(r"\]\(([^)\n]+)\)", replace, text)


def with_language_link(text, target, label):
    lines = text.rstrip("\n").splitlines()
    title = next((i for i, line in enumerate(lines) if line.startswith("# ")), -1)
    lines[title + 1:title + 1] = ["", f"[{label}]({target})"]
    return "\n".join(lines) + "\n"


def write_document_pair(path, chinese, english):
    path = Path(path)
    english_path = path.with_name(path.stem + "-en.md")
    chinese = with_language_link(chinese, english_path.name, "English")
    english = with_language_link(english_links(english), path.name, "中文")
    for target, content in ((path, chinese), (english_path, english)):
        if not target.exists() or target.read_text(encoding="utf-8") != content:
            target.write_text(content, encoding="utf-8")
