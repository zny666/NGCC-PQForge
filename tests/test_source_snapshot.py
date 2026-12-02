"""Check source snapshot pins, input hashes and path containment."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from source_snapshot import source_commit


class SnapshotTest(unittest.TestCase):
    def test_pin_and_changed_source(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / "algorithm.c"
            source.write_bytes(b"int example(void) { return 1; }\n")
            data = {"source_commit": "pinned", "files": {
                source.name: hashlib.sha256(source.read_bytes()).hexdigest()}}
            receipt = root / "upstream.json"
            receipt.write_text(json.dumps(data))
            self.assertEqual(source_commit(root, "pinned"), "pinned")
            with self.assertRaisesRegex(ValueError, "commit differs"):
                source_commit(root, "other")
            source.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "changed or is missing"):
                source_commit(root, "pinned")
            data["files"] = {"../outside.c": "digest"}
            receipt.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "changed or is missing"):
                source_commit(root, "pinned")


if __name__ == "__main__":
    unittest.main()
