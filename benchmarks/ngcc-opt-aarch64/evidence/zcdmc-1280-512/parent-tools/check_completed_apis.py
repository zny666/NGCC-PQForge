"""Admitted parent independent digest and full API gates for completed lanes."""
import json
from pathlib import Path
import sys
from calibrate_zc import run, HERE

entries = json.loads((HERE / "agents.json").read_text())["agents"]
names = sys.argv[1:] or [e["name"] for e in entries]
for name in names:
    entry = next(e for e in entries if e["name"] == name)
    result = json.loads((Path(entry["lane"]) / "result.json").read_text())
    identity = entry["candidate_id"]
    for side in ("installed", "candidate"):
        lib = result["libraries"][side]["path"]
        destination = str(HERE / (name + "-" + side + "-oracle.json"))
        if identity == "hash-34":
            argv = [sys.executable, "-B", str(HERE / "parent_wchain_oracle.py"), lib, destination]
        else:
            argv = [sys.executable, "-B", str(HERE / "parent_zc_oracle.py"), identity, lib, destination]
        run(name + "-" + side + "-oracle", argv)
    run(name + "-parent-api", [sys.executable, "-B", str(HERE / "parent_hash_api.py"),
        identity, result["libraries"]["installed"]["path"], result["libraries"]["candidate"]["path"],
        str(HERE / (name + "-parent-api.json"))])
print(json.dumps({"status": "PASS", "checked": names}))
