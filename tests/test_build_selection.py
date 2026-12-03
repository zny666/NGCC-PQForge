"""Verify explicit selection, capability errors and isolated Make enumeration."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_selection import resolve_selection, reference_parameters, prune_previous_selection


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="pqforge-selection-")
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)

    def resolve(self, rows, **kwargs):
        return resolve_selection({"schema": 1, "candidates": rows},
                                 ROOT / "vendor/ngcc", self.work, "aarch64", **kwargs)["candidates"]

    def test_scalar_only_has_no_reference_and_each_candidate_has_its_own_parameters(self):
        rows = self.resolve([{"id": "kem-35", "parameters": ["192"], "backends": ["scalar"]},
                             {"id": "kem-20", "parameters": ["128", "256"], "backends": ["scalar"]}])
        self.assertEqual(rows[0]["backends"], ["scalar"])
        self.assertEqual(rows[0]["parameters"], ["Scloudplus-192-AES-packed10"])
        self.assertEqual(rows[1]["parameters"], ["MAMBA-Frost-128", "MAMBA-Frost-256"])

    def test_core_only_and_frost_only_have_no_scloud_dependency(self):
        self.assertEqual(self.resolve([]), [])
        self.assertEqual([r["id"] for r in self.resolve([{"id": "kem-20"}])], ["kem-20"])

    def test_auto_uses_available_backends_and_legacy_defaults(self):
        self.assertEqual(self.resolve([{"id": "kem-35"}])[0]["backends"], ["scalar"])
        row = self.resolve([{"id": "kem-35"}], simd=False, levels=["256"])[0]
        self.assertEqual(row["backends"], ["scalar"])
        self.assertEqual(row["parameters"], ["Scloudplus-256-AES-packed10"])

    def test_rejects_unavailable_architecture_or_candidate_backend(self):
        for row in ({"id": "kem-35", "backends": ["avx2"]},
                    {"id": "kem-35", "backends": ["neon"]},
                    {"id": "kem-20", "backends": ["neon"]},
                    {"id": "kem-01", "backends": ["scalar"]}):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "unavailable backends"):
                self.resolve([row])

    def test_rejects_typo_duplicate_and_empty_selections(self):
        for rows in ([{"id": "kem-00"}], [{"id": "kem-20"}, {"id": "kem-20"}],
                     [{"id": "kem-20", "paramters": ["128"]}],
                     [{"id": "kem-20", "parameters": []}],
                     [{"id": "kem-35", "backends": ["auto", "neon"]}],
                     [{"id": "kem-35", "parameters": ["128", "Scloudplus-128-AES-packed10"]}]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.resolve(rows)

    def test_reference_parameter_subset_does_not_include_other_parameters(self):
        row = self.resolve([{"id": "kem-01", "parameters": ["Aigis-enc2"],
                             "backends": ["reference"]}])[0]
        self.assertEqual(row["parameters"], ["Aigis-enc2"])
        self.assertTrue((self.work / "kem-01/src/Aigis-enc2").is_symlink())
        self.assertFalse((self.work / "kem-01/lib").exists())
        with self.assertRaisesRegex(ValueError, "unknown parameters"):
            self.resolve([{"id": "kem-01", "parameters": ["typo"]}])

    def test_all_reference_parameters_are_read_from_makefiles(self):
        available = reference_parameters(ROOT / "vendor/ngcc", self.work, "kem-01")
        row = self.resolve([{"id": "kem-01"}])[0]
        self.assertEqual(set(row["parameters"]), set(available))
        self.assertEqual(len(available), 3)

    def test_make_parse_time_kat_aliases_do_not_modify_source_links(self):
        directory = ROOT / "vendor/ngcc/kem-40/kat_ref"
        before = {path.name: path.readlink() for path in directory.iterdir() if path.is_symlink()}
        reference_parameters(ROOT / "vendor/ngcc", self.work, "kem-40")
        after = {path.name: path.readlink() for path in directory.iterdir() if path.is_symlink()}
        self.assertEqual(before, after)
        self.assertFalse((self.work / "kem-40/kat_ref").is_symlink())

    def test_integrated_backends_reject_unimplemented_parameter_family(self):
        with self.assertRaisesRegex(ValueError, "no integrated backend"):
            self.resolve([{"id": "kem-35", "parameters": ["Scloudplus-128-SM3-packed10"],
                           "backends": ["scalar"]}])
        row = self.resolve([{"id": "kem-35", "parameters": ["Scloudplus-128-SM3-packed10"],
                             "backends": ["reference"]}])[0]
        self.assertEqual(row["parameters"], ["Scloudplus-128-SM3-packed10"])

    def test_reconfiguration_removes_only_retired_managed_libraries(self):
        previous = {"schema": 1, "candidates": self.resolve(
            [{"id": "kem-35", "parameters": ["128"], "backends": ["scalar"]}])}
        current = {"schema": 1, "candidates": self.resolve(
            [{"id": "kem-35", "parameters": ["128"], "backends": ["reference"]}])}
        directory = self.work / "lib"
        directory.mkdir()
        for name in ("libpqf_scloud_128_scalar.dylib", "libpqf_scloud_128_asm.dylib",
                     "user-library.dylib"):
            (directory / name).write_text("preserve unless retired")
        prune_previous_selection(previous, current, self.work)
        self.assertFalse((directory / "libpqf_scloud_128_scalar.dylib").exists())
        self.assertTrue((directory / "libpqf_scloud_128_asm.dylib").exists())
        self.assertTrue((directory / "user-library.dylib").exists())


if __name__ == "__main__":
    unittest.main()
