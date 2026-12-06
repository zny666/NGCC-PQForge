import json
from pathlib import Path
import sys

L = Path(__file__).resolve().parent
sys.path.insert(0, str(L / "parent-tools"))
from review_hash_samples import review

paths = {side: [str(L/f"formal-{side}-{batch}.json") for batch in range(3)]
         for side in ("installed", "candidate")}
result = review("hash-27", "Vedak-1024", paths, 256)
(L/"timing-review.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps({"gate": result["parent_timing_gate"],
                 "reductions": {clock: result["statistics"][clock]["e2e_reduction_percent"]
                                for clock in ("wall", "cpu")}}))
