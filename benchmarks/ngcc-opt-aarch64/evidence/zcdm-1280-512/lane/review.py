import json
from pathlib import Path
import sys

L = Path(__file__).resolve().parent
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/breadth-r05")
from review_hash_samples import review

paths = {side: [str(L / f"formal-{side}-{batch}.json") for batch in range(3)]
         for side in ("installed", "candidate")}
result = review("hash-30", "ZC-DM-1280-512", paths, 256)
(L / "timing-review.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
