"""Check overlay isolation, exact sample identities and honest acceptance gates."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from rva23_optimization import prepare_api, overlay_inputs, BACKEND
from archive_rva23_optimization import pack
from benchmark_rva23_optimization import compare, validate
from performance import expected_instance, assembly_jobs


class Rva23OptimizationTests(unittest.TestCase):
    def test_shared_dependencies_are_transitive_and_unrelated_edits_do_not_invalidate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            opt = root / "opt"
            candidate, shared = opt / "hash-01", opt / "_shared"
            candidate.mkdir(parents=True)
            shared.mkdir()
            (candidate / "kernel.S").write_text('#include "../_shared/core.inc"\n')
            (shared / "core.inc").write_text('#include "constants.inc"\n')
            (shared / "constants.inc").write_text(".quad 1\n")
            (shared / "unrelated.inc").write_text(".quad 2\n")
            with patch("rva23_optimization.ROOT", root), patch("rva23_optimization.OPT", opt):
                inputs = overlay_inputs(candidate)
                self.assertEqual(set(inputs), {"opt/hash-01/kernel.S", "opt/_shared/core.inc",
                                              "opt/_shared/constants.inc"})
                (shared / "unrelated.inc").write_text(".quad 3\n")
                self.assertEqual(overlay_inputs(candidate), inputs)
                (shared / "constants.inc").write_text(".quad 4\n")
                self.assertNotEqual(overlay_inputs(candidate), inputs)

    def test_archive_is_deterministic_and_rejects_changed_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "sample.json"
            source.write_text('{"validation":"pass"}\n')
            files = {"sample.json": (source, hashlib.sha256(source.read_bytes()).hexdigest())}
            pack(files, root / "one.tar.gz")
            pack(files, root / "two.tar.gz")
            self.assertEqual((root / "one.tar.gz").read_bytes(), (root / "two.tar.gz").read_bytes())
            source.write_text("changed")
            with self.assertRaisesRegex(ValueError, "changed while reading"):
                pack(files, root / "invalid.tar.gz")

    def data(self, backend="Reference_Implementation", timing=3000):
        return {"schema": 1, "unit": "ns", "validation": "pass", "id": "kem-01",
                "instance": "Aigis-enc1", "scope": "pqforge-reference-api",
                "actual_backend": backend, "samples": 3, "message_bytes": 56,
                "measurements": [{"keygen": timing, "encaps": timing}] * 3,
                "cpu_measurements": [{"keygen": timing, "encaps": timing}] * 3,
                "public_case_fnv1a64": ["a", "b", "c"]}

    def test_overlay_api_changes_only_private_copy_and_labels_assembly(self):
        path = ROOT / "vendor/ngcc/api/link_rules.mk"
        before = hashlib.sha256(path.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as directory:
            prepare_api(Path(directory))
            text = (Path(directory) / "api/link_rules.mk").read_text()
            self.assertIn("PQF_REMOVE_$(1)", text)
            self.assertIn("PQF_ADD_$(1)", text)
            self.assertIn(BACKEND, text)
            assembly_rule = text.split("else ifeq ($$(suffix $(2)),.S)", 1)[1].split("\n", 2)[1]
            self.assertIn("$(NGCC_ASFLAGS)", assembly_rule)
            self.assertNotIn("$(NGCC_CFLAGS)", assembly_rule)
            self.assertLess(text.index("PQF_REMOVE_$(1)"), text.index("OBJS_$(1) :="))
            prepare_api(Path(directory))
            self.assertEqual((Path(directory) / "api/link_rules.mk").read_text(), text)
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), before)

    def test_operation_and_end_to_end_gains_are_separate_and_zero_is_not_infinite_gain(self):
        base, opt = self.data(), self.data(BACKEND, 1000)
        rows = compare(base, opt)
        self.assertTrue(all(row["performance_status"] == "pass" for row in rows))
        opt["measurements"] = [{"keygen": 2000, "encaps": 0}] * 3
        rows = {row["operation"]: row for row in compare(base, opt)}
        self.assertEqual(rows["keygen"]["performance_status"], "below_target")
        self.assertEqual(rows["encaps"]["performance_status"], "clock_limited")
        self.assertIsNone(rows["encaps"]["wall_speedup"])
        self.assertEqual(rows["end_to_end"]["wall_speedup"], 3)

    def test_hash_batch_policy_and_raw_normalization_are_verified(self):
        data = self.data()
        data["measurements"] = [{"hash": 12.5}] * 3
        data["cpu_measurements"] = [{"hash": 25.0}] * 3
        data["hash_repetitions"] = 8
        data["hash_batch_elapsed_ns"] = [100] * 3
        data["hash_batch_cpu_elapsed_ns"] = [200] * 3
        validate(data, "kem-01", "kem-01/lib/libAigis-enc1.so",
                 "Reference_Implementation", 3, 56, 8)
        changed = copy.deepcopy(data)
        changed["hash_batch_elapsed_ns"][1] = 101
        with self.assertRaisesRegex(ValueError, "normalized hash"):
            validate(changed, "kem-01", "kem-01/lib/libAigis-enc1.so",
                     "Reference_Implementation", 3, 56, 8)
        changed = copy.deepcopy(data)
        changed["hash_repetitions"] = 1
        with self.assertRaisesRegex(ValueError, "repetition policies"):
            compare(data, changed)

    def test_kex_end_to_end_does_not_double_count_protocol_passes(self):
        base, opt = self.data(), self.data(BACKEND, 1000)
        base["measurements"] = [{"pass1": 2000, "pass2": 2000, "complete_protocol": 6000}] * 3
        base["cpu_measurements"] = copy.deepcopy(base["measurements"])
        opt["measurements"] = [{"pass1": 800, "pass2": 800, "complete_protocol": 2000}] * 3
        opt["cpu_measurements"] = copy.deepcopy(opt["measurements"])
        row = next(row for row in compare(base, opt) if row["operation"] == "end_to_end")
        self.assertEqual(row["baseline_wall_median_ns"], 6000)
        self.assertEqual(row["wall_speedup"], 3)

    def test_changed_public_output_or_wrong_operation_cannot_pass(self):
        base, opt = self.data(), self.data(BACKEND, 10)
        opt["public_case_fnv1a64"][1] = "different"
        with self.assertRaisesRegex(ValueError, "public outputs"):
            compare(base, opt)
        opt = self.data(BACKEND, 10)
        opt["measurements"] = [{"wrong_operation": 10}] * 3
        with self.assertRaisesRegex(ValueError, "operations differ"):
            compare(base, opt)

    def test_sample_backend_and_api_aliases_are_preserved(self):
        validate(self.data(BACKEND), "kem-01", "kem-01/lib/libAigis-enc1.so", BACKEND, 3, 56)
        with self.assertRaisesRegex(ValueError, "identity"):
            validate(self.data(), "kem-01", "kem-01/lib/libAigis-enc1.so", BACKEND, 3, 56)
        data = json.loads((ROOT / "benchmarks/data/aarch64/performance.json").read_text())
        aliases = [r for r in data["statuses"] if "instance" in r and
                   r["instance"] != Path(r["module"]).stem.removeprefix("lib")]
        self.assertTrue(aliases)
        for row in aliases:
            self.assertEqual(expected_instance(row["id"], row["module"]), row["instance"])

    def test_assembly_missing_module_and_tampered_receipts_are_rejected(self):
        plan = {"candidates": [{"id": "kem-01", "parameters": ["Aigis-enc1"], "backends": ["asm"]}]}
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            modules, reports = root / "modules", root / "reports"
            reports.mkdir()
            with self.assertRaisesRegex(ValueError, "missing or duplicate"):
                assembly_jobs(modules, reports, plan)
            module = modules / "kem-01/lib/libAigis-enc1.so"
            module.parent.mkdir(parents=True)
            module.write_bytes(b"assembly module")
            inventory = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())
            receipt = {"build_exit": 0, "backend": BACKEND, "architecture": "riscv64",
                       "source_commit": inventory["harness_commit"],
                       "modules": [{"id": "kem-01", "path": "kem-01/lib/libAigis-enc1.so",
                                    "sha256": hashlib.sha256(module.read_bytes()).hexdigest()}]}
            (reports / "kem-01.build.json").write_text(json.dumps(receipt))
            with patch("performance.platform.machine", return_value="riscv64"):
                jobs, _ = assembly_jobs(modules, reports, plan)
                self.assertEqual(jobs[0]["backend"], BACKEND)
                module.write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "hash"):
                    assembly_jobs(modules, reports, plan)


if __name__ == "__main__":
    unittest.main()
