"""Finish immutable vendor proof after a lost tool session, without retiming."""
import hashlib
import json
from pathlib import Path
import tarfile

L = Path(__file__).resolve().parent
proof = json.loads((L / "formal-full-binding.json").read_text())
assert proof["status"] == "PASS" and len(proof["records"]) == 180
for record in proof["records"]:
    assert len(record["all_256_digest_hex"]) == 256
    raw = L / f"formal-{record['side']}-{record['batch']}.json"
    assert hashlib.sha256(raw.read_bytes()).hexdigest() == record["raw_sha256"]
    assert json.loads(raw.read_text())["public_case_fnv1a64"][record["sample"]] == record["checksum"]
vendor = {}
with tarfile.open(L / "frozen.tar.gz", mode="r|gz") as archive:
    for member in archive:
        if not member.isfile() or not member.name.startswith("vendor/ngcc/"):
            continue
        digest = hashlib.sha256(archive.extractfile(member).read()).hexdigest()
        for side in ("installed", "candidate"):
            assert hashlib.sha256((L / side / "project" / member.name).read_bytes()).hexdigest() == digest
        vendor[member.name] = digest
(L / "all-vendor-preservation.json").write_text(json.dumps({
    "status": "PASS", "files": len(vendor), "both_sides_exact_archive_equal": True,
    "sha256": vendor}, indent=2) + "\n")
print(json.dumps({"status": "PASS", "bound_samples_per_side": 90, "vendor_files": len(vendor)}))
