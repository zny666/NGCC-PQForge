"""Check that parameter selection promotes local vectors with their manifests."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from promote_ngcc_sources import selected_kats
from refresh_ngcc_author_kats import canonical


class SourcePromotionTest(unittest.TestCase):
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
