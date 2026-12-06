import json
from pathlib import Path
import sys

L = Path(__file__).resolve().parent
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r04")
from review_hash_samples import review

paths = {side: [str(L / f"formal-{side}-{i}.json") for i in range(3)]
         for side in ("installed", "candidate")}
result = review("hash-27", "Vedak-512", paths, 256)
(L / "timing-review.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"gate": result["parent_timing_gate"],
                 "wall": result["statistics"]["wall"]["e2e_reduction_percent"],
                 "cpu": result["statistics"]["cpu"]["e2e_reduction_percent"]}))
