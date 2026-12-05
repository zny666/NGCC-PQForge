"""Parent-readable byte and raw-statistics verification; no timing or subprocesses."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys

LANE = Path(__file__).resolve().parent
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r05")
from review_hash_samples import review


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name):
    return json.loads((LANE / name).read_text())


binding = load("FINAL-BINDING.json")
for relative, digest in binding["files"].items():
    assert sha(LANE / relative) == digest, relative
proof = load("proof-manifest.json")
for relative, digest in proof["files"].items():
    assert sha(LANE / relative) == digest, relative
for identity in proof["cache_only_binary_identities"].values():
    assert sha(Path(identity["path"])) == identity["sha256"]
manifest = load("source-manifest.json")
for identity in manifest["files"].values():
    assert sha(LANE / identity["snapshot"]) == identity["sha256"]
for identity in manifest["tools"].values():
    assert sha(Path(identity["resolved"])) == identity["sha256"]
paths = {side: [str(LANE / f"formal-{side}-{batch}.json") for batch in range(3)]
    for side in ("installed", "candidate")}
actual = review("hash-31", "ZC-DMC-1280-512", paths, 256)
assert actual == load("timing-review.json")
assert actual["parent_timing_gate"] == binding["decision"] == "HOLD"
full = load("formal-full-checksums.json")["outputs"]
for side in ("installed", "candidate"):
    identity = manifest["libraries"][side]
    lib = C.CDLL(identity["path"])
    ptr = C.POINTER(C.c_ubyte)
    lib.CryptHash.argtypes = [C.c_int, ptr, C.c_ulonglong, ptr]
    lib.CryptHash.restype = C.c_int
    message = bytes.fromhex(full[side]["message_hex"])
    source = (C.c_ubyte * len(message)).from_buffer_copy(message)
    out = (C.c_ubyte * 64)()
    assert lib.CryptHash(512, source, len(message)*8, out) == 0
    assert bytes(out).hex() == full[side]["digest_hex"]
    assert bytes(source) == message
for name in ("seal", "patch-check"):
    assert load(name + ".exit.json")["exit"] == 0
result = {"schema": 1, "status": "PASS", "decision": "HOLD",
    "binding_sha256": sha(LANE / "FINAL-BINDING.json"), "proof_files": len(proof["files"]),
    "source_files": len(manifest["files"]), "raw_statistics_reproduced": True,
    "actual_full_module_bytes_reproduced": True, "patch_check_exit": 0}
(LANE / "seal-verification.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
