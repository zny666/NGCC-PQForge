"""Check that parameter selection promotes local vectors with their manifests."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from promote_ngcc_sources import compiled_file, selected_kats, snapshot_source_ignore
from refresh_ngcc_author_kats import canonical


class SourcePromotionTest(unittest.TestCase):
    def test_author_kat_api_directory_is_retained(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "kat").mkdir()
            (root / "kat/KEM_AlgorithmInstance.c").write_text("int kem(void) { return 0; }\n")
            (root / "compiled").write_bytes(b"\x7fELF" + b"\0" * 20)
            ignored = snapshot_source_ignore(root, ["kat", "compiled", "Test_Vectors"])
            self.assertNotIn("kat", ignored)
            self.assertIn("compiled", ignored)
            self.assertIn("Test_Vectors", ignored)

    def test_extensionless_compiled_outputs_are_not_source_tables(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            output = root / "PQCgenKAT"
            table = root / "precomputed.h"
            output.write_bytes(b"\x7fELF" + b"\0" * 20)
            table.write_bytes(b"static const int precomputed[] = {1, 2};\n")
            self.assertTrue(compiled_file(output))
            self.assertFalse(compiled_file(table))

    def test_parameter_specific_local_vectors_and_conflicting_expectations(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            rows, instances = [], {}
            for label in ("ProfileA", "ProfileB"):
                origin = root / label
                candidate = origin / "sign-19"
                candidate.mkdir(parents=True)
                content = f"Count = 0\nPK = {label}\n"
                digest = canonical(content, "strict")
                filename = f"KAT_SIG_{label}.txt"
                (candidate / "kat.sha256").write_text(
                    f"{digest} strict {label}/{filename}\n")
                # The original submission copy deliberately disagrees.
                old = candidate / "Author/Test_Vectors" / filename
                old.parent.mkdir(parents=True)
                old.write_text("Count = 0\nPK = stale\n")
                local = candidate / "Test_Vectors" / filename
                local.parent.mkdir()
                local.write_text(content)
                name = f"lib{label}.so"
                rows.append({"id": "sign-19", "file": name, "source_origin": str(origin)})
                instances[name] = label
            entries, vectors = selected_kats("sign-19", rows, instances)
            self.assertEqual(len(entries), 2)
            self.assertEqual(len(vectors), 2)
            self.assertTrue(all(path.parts[0] == "Test_Vectors" for path in vectors))
            with patch("promote_ngcc_sources.vector_files",
                       side_effect=AssertionError("source-only export must not scan vector bodies")):
                digest_entries, no_vectors = selected_kats(
                    "sign-19", rows, instances, collect_vectors=False)
            self.assertEqual(digest_entries, entries)
            self.assertEqual(no_vectors, {})
            for path, data in vectors.items():
                label = path.stem.removeprefix("KAT_SIG_")
                self.assertEqual(canonical(data.decode(), "strict"),
                                 entries[f"{label}/{path.name}"].split()[0])
            conflict = root / "conflicting/sign-19"
            conflict.mkdir(parents=True)
            (conflict / "kat.sha256").write_text(
                "different strict ProfileA/KAT_SIG_ProfileA.txt\n")
            rows.append({**rows[0], "source_origin": str(conflict.parent)})
            with self.assertRaisesRegex(ValueError, "conflicting selected KAT expectations"):
                selected_kats("sign-19", rows, instances)


if __name__ == "__main__":
    unittest.main()
