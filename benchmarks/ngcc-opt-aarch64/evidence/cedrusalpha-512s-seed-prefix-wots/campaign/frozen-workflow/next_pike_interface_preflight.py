"""Check new KEM replay methods on known completed original PIKE modules."""
import json
from pathlib import Path
import sys
from next_pair import H, budget, save, sha
from next_pike_verify import API

assert len(sys.argv) == 2 and sys.argv[1] in ("2", "3")
level = int(sys.argv[1])
root = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/kem31-opt")
plan = json.loads((root / "r0-paired/plan.json").read_text())
record = next(row for row in plan["profiles"] if row["parameter"] == f"NGCC-{level}")
lib = Path(record["optimized_path"])
assert sha(lib) == record["sha256"]
dest = H / f"pike{level}-interface-preflight.json"
assert not dest.exists()
with budget.slot():
    api = API(lib)
    seed = bytes(range(48))
    api.seed(seed)
    key = api.keygen(1)
    enc = api.enc(key[0], 7)
    assert enc[0] == 0 and enc[1:3] == (api.sizes["ss"], api.sizes["ct"])
    dec = api.dec(key[1], enc[4], 15)
    assert dec[0] == 0 and dec[1] == api.sizes["ss"] and dec[2] == enc[3]
    assert len(key[2]) == len(enc[5]) == len(dec[3]) == 165
    assert all(len(value[0]) == 64 and len(value[1]) == 165
               for value in (key[3], enc[6], dec[4]))
    api.seed(seed)
    assert api.keygen(1) == key
    assert api.enc(key[0], 7) == enc
    assert api.dec(key[1], enc[4], 15) == dec
save(dest, dict(status="PASS", level=level, sizes=api.sizes,
    library=str(lib), library_sha256=sha(lib), original_plan_sha256=sha(root / "r0-paired/plan.json"),
    seed_schedule="One original case repeated exactly with uninterrupted DRNG and cloned probes.",
    offsets=[1, 7, 15], coordinator_sha256=sha(H / "next_pike_verify.py"),
    full_candidate_acceptance_pending=True))
print("PIKE ORIGINAL INTERFACE PREFLIGHT PASS", level, flush=True)
