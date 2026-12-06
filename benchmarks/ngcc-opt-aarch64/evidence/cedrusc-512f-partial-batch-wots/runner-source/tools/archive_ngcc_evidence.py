#!/usr/bin/env python3
"""Archive small build/repair records and hash full logs kept outside the repo."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--records", nargs="+", type=Path, required=True)
    p.add_argument("--log-dirs", nargs="*", type=Path, default=[])
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    records = [{"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "record": json.loads(path.read_text())} for path in a.records]
    logs = {}
    for root in a.log_dirs:
        for path in ([root] if root.is_file() else sorted(root.glob("*.log"))):
            data = path.read_bytes()
            lines = data.decode(errors="replace").splitlines()
            logs[str(path)] = {
                "path": str(path), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                "results": [line for line in lines if line.startswith(("RESULT ", "LOAD_FAIL"))],
            }
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"schema": 1, "collected_at": datetime.now(timezone.utc).isoformat(),
                                  "scope": "File snapshots at collection time; active batch logs can grow.",
                                  "records": records, "logs": list(logs.values())},
                                  ensure_ascii=False, indent=2) + "\n")
    print(f"Archived {len(records)} records and hashes for {len(logs)} logs")


if __name__ == "__main__":
    main()
