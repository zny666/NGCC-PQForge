"""Verify architecture segregation, relocation integrity and collector coverage."""
import hashlib
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from source_snapshot import integrated_source_paths, source_commit


class SourceLayoutTest(unittest.TestCase):
    def test_target_directories_and_candidate_adapters(self):
        self.assertEqual({p.name for p in (ROOT / "vendor").iterdir() if p.is_dir()},
                         {"ngcc", "ngcc-opt-x86_64", "ngcc-opt-aarch64", "ngcc-opt-rva23"})
        self.assertFalse((ROOT / "src/algorithms").exists())
        for identity in ("kem-20", "kem-35"):
            self.assertTrue((ROOT / "vendor/ngcc" / identity / "pqforge/adapter.c").is_file())
        for arch, backend in (("aarch64", "neon"), ("x86_64", "avx2")):
            root = ROOT / "vendor" / ("ngcc-opt-" + arch)
            receipt = json.loads((root / "upstream.json").read_text())
            self.assertEqual(receipt["architecture"], arch)
            source_commit(root, receipt["source_commit"])
            # Upstream receipt covers immutable imported kernels; local assembly
            # overlays are additional inputs and have separate build receipts.
            kernels = [root / path for path in receipt["files"] if path.endswith(".c")]
            if arch == "x86_64":
                self.assertTrue(kernels)
            self.assertTrue(all(p.is_relative_to(root / "kem-35" / backend) for p in kernels))
        # RVA23 follows the aarch64 asm-overlay convention: candidate directories
        # carry implementation.json plus .S kernels and referenced C glue. Every
        # C file must belong to a declared overlay and be referenced by it, or
        # live in _shared as a referenced component / declared build-time fallback.
        rva23 = ROOT / "vendor/ngcc-opt-rva23"
        shared = rva23 / "_shared"
        fallbacks = json.loads((shared / "fallbacks.json").read_text())
        self.assertEqual(fallbacks["schema"], 1)
        fallback_paths = set()
        for row in fallbacks["fallbacks"]:
            target = shared / row["path"]
            self.assertTrue(target.is_file(), target)
            self.assertTrue((shared / row["primary"]).is_file(), target)
            self.assertTrue(row["reason"], target)
            fallback_paths.add(target.resolve())
        referenced_shared = set()
        for manifest in sorted(rva23.glob("*/implementation.json")):
            config = json.loads(manifest.read_text())
            for entry in [config.get("default", {}), *config.get("overrides", {}).values()]:
                for value in [*entry.get("replace", {}).values(), *entry.get("add", [])]:
                    resolved = (manifest.parent / value).resolve()
                    if resolved.is_relative_to(shared.resolve()):
                        referenced_shared.add(resolved)
        for path in rva23.rglob("*.c"):
            if path.is_relative_to(shared):
                self.assertIn(path.resolve(), referenced_shared | fallback_paths, path)
                continue
            candidate = path.relative_to(rva23).parts[0]
            manifest = rva23 / candidate / "implementation.json"
            self.assertTrue(manifest.is_file(), path)
            config = json.loads(manifest.read_text())
            self.assertEqual(config["schema"], 1)
            self.assertEqual(config["id"], candidate)
            referenced = set()
            for entry in [config.get("default", {}), *config.get("overrides", {}).values()]:
                referenced.update(entry.get("replace", {}).values())
                referenced.update(entry.get("add", []))
            self.assertIn(str(path.relative_to(rva23 / candidate)), referenced, path)
        for manifest in sorted(rva23.glob("*/implementation.json")):
            config = json.loads(manifest.read_text())
            self.assertTrue(config["parameters"], manifest)
            self.assertTrue(config["assembly"], manifest)
            for asm in config["assembly"]:
                self.assertEqual(Path(asm).suffix, ".S", manifest)
                self.assertTrue((manifest.parent / asm).is_file(), manifest)

    def test_preserved_input_bytes(self):
        receipt = json.loads((ROOT / "vendor/source-layout.json").read_text())
        for row in receipt["relocations"] + receipt["deduplicated_inputs"]:
            target = ROOT / row["to"]
            self.assertTrue(target.is_file(), row)
            self.assertEqual(hashlib.sha256(target.read_bytes()).hexdigest(), row["sha256"], row)
            if target.suffix == ".md":
                english = ROOT / row["english"]
                self.assertEqual(english, target.with_name(target.stem + "-en.md"))
                self.assertEqual(hashlib.sha256(english.read_bytes()).hexdigest(),
                                 row["english_sha256"], row)
                self.assertEqual(len(row["original_sha256"]), 64, row)
            self.assertFalse((ROOT / row["from"]).exists(), row)

    def test_collectors_cover_moved_inputs(self):
        paths = {str(p.relative_to(ROOT)) for p in integrated_source_paths(ROOT)}
        self.assertIn("vendor/ngcc/kem-20/pqforge/adapter.c", paths)
        self.assertIn("vendor/ngcc/kem-35/pqforge/adapter.c", paths)
        self.assertIn("vendor/ngcc-opt-aarch64/kem-14/glue/DTRU-Light/auxfunc.c", paths)
        self.assertIn("vendor/ngcc-opt-x86_64/kem-35/avx2/matrix_avx2.c", paths)
        self.assertIn("vendor/ngcc/upstream.json", paths)


if __name__ == "__main__":
    unittest.main()
