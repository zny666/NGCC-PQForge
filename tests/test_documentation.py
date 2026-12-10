"""Validate documentation navigation and Markdown-only fingerprint updates."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_documentation import check, heading_anchors, link_targets, large_tables
from update_documentation_hashes import update


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class DocumentationTest(unittest.TestCase):
    def test_table_limit_counts_the_last_row_and_ignores_code_examples(self):
        header = "| Parameter | Value |\n|---|---|\n"
        rows = "".join(f"| p{i} | {i} |\n" for i in range(21))
        self.assertEqual(large_tables(header + rows + "\n"), [
            {"line": 1, "rows": 21, "columns": 2}])
        self.assertEqual(large_tables(header + rows.rsplit("\n", 2)[0] + "\n"), [])
        self.assertEqual(large_tables("```md\n" + header + rows + "```\n"), [])

    def test_adjacent_small_tables_remain_separate(self):
        table = "| Parameter | Value |\n|---|---|\n" + "| p | 1 |\n" * 12
        self.assertEqual(large_tables(table + table), [])

    def test_literal_notation_and_examples_are_not_links(self):
        text = """# Example
`h = Laurus[c,fid](M, |h|)`
A[0][0] and pqf_idx[2][2][64]
```md
[example](missing.md)
```
    [indented](missing.md)
[actual](<folder with spaces/data.csv>)
[reference][dataset]
[dataset]: data.json "Data"
<a href="README.md#example">Read</a>
"""
        targets = [target for _, target in link_targets(text)]
        self.assertEqual(targets, ["folder with spaces/data.csv", "data.json",
                                  "data.json", "README.md#example"])

    def test_inline_heading_text_duplicates_and_explicit_anchor(self):
        self.assertEqual(heading_anchors(
            '# 调用 `foo()`\n# 调用 `foo()`\n<a id="custom"></a>\n'
            '```md\n# Ignored\n```\n'),
            {"调用-foo", "调用-foo-1", "custom"})

    def test_relative_files_anchors_pairs_and_escaped_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            doc = root / "README.md"
            english = root / "README-en.md"
            doc.write_text('# 示例\n[English](README-en.md)\n'
                           '[数据](<data folder/sample(1).csv>)\n'
                           '[章节](README-en.md#use-api)\n', encoding="utf-8")
            english.write_text('# Example\n[中文](README.md)\n## Use `api`\n', encoding="utf-8")
            data = root / "data folder/sample(1).csv"
            data.parent.mkdir()
            data.write_text("value\n1\n")
            self.assertEqual(check(root, [doc, english])[2], [])
            data.unlink()
            self.assertTrue(any("missing file" in e for e in check(root, [doc])[2]))
            doc.write_text('# 示例\n[坏锚点](README-en.md#absent)\n'
                           '[越界](../outside.md)\n[缺少定义][undefined]\n', encoding="utf-8")
            errors = check(root, [doc])[2]
            self.assertTrue(any("missing heading" in e for e in errors))
            self.assertTrue(any("escapes repository" in e for e in errors))
            self.assertTrue(any("undefined reference" in e for e in errors))
            doc.write_text("# 示例\n", encoding="utf-8")
            self.assertTrue(any("missing language switch" in e for e in check(root, [doc])[2]))
            api = root / "docs/en/api.md"
            api.parent.mkdir(parents=True)
            api.write_text("# API\n")
            doc.write_text("# 示例\n[English](README-en.md)\n[API](docs/en/api.md)\n",
                           encoding="utf-8")
            self.assertTrue(any("wrong documentation language" in e for e in check(root, [doc])[2]))
            english.unlink()
            self.assertTrue(any("missing language pair" in e for e in check(root, [doc])[2]))

    def test_hash_update_preserves_provenance_and_rejects_source_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            vendor = root / "vendor/ngcc"
            vendor.mkdir(parents=True)
            zh, en, source = [vendor / name for name in ("README.md", "README-en.md", "kernel.c")]
            zh.write_text("# 中文\n", encoding="utf-8")
            en.write_text("# English\n")
            source.write_text("int value = 1;\n")
            original_sha = digest(zh)
            manifest = vendor / "upstream.json"
            provenance = {"default_language": "zh", "original_documents": {
                "README.md": {"original_sha256": original_sha}}}
            original = {"source_commit": "fixed-pin", "files": {
                path.name: digest(path) for path in (zh, en, source)},
                "documentation_localization": provenance}
            manifest.write_text(json.dumps(original))
            layout = root / "vendor/source-layout.json"
            row = {"from": "old/README.md", "to": "vendor/ngcc/README.md",
                   "sha256": original_sha, "original_sha256": original_sha,
                   "english": "vendor/ngcc/README-en.md", "english_sha256": digest(en)}
            layout.write_text(json.dumps({"relocations": [row], "deduplicated_inputs": []}))
            zh.write_text("# 新说明\n", encoding="utf-8")
            before = manifest.read_bytes()
            self.assertEqual(set(update(root)), {"vendor/ngcc/upstream.json", "vendor/source-layout.json"})
            self.assertEqual(manifest.read_bytes(), before)
            source.write_text("int value = 2;\n")
            with self.assertRaisesRegex(ValueError, "non-Markdown source changed"):
                update(root, write=True)
            self.assertEqual(manifest.read_bytes(), before)
            source.write_text("int value = 1;\n")
            update(root, write=True)
            current = json.loads(manifest.read_text())
            self.assertEqual(current["source_commit"], "fixed-pin")
            self.assertEqual(current["documentation_localization"], provenance)
            self.assertEqual(current["files"]["README.md"], digest(zh))
            self.assertEqual(json.loads(layout.read_text())["relocations"][0]["original_sha256"],
                             original_sha)
            self.assertEqual(update(root), [])


if __name__ == "__main__":
    unittest.main()
