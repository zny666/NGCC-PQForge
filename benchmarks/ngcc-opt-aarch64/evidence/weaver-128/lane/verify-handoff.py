import hashlib
import json
from pathlib import Path
import sys
import time
import traceback

L = Path(__file__).resolve().parent
start = time.monotonic()
tag = sys.argv[1] if len(sys.argv) > 1 else "verify-handoff"
command = ["/opt/homebrew/bin/python3.12", "-B",
           "/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py",
           "/opt/homebrew/bin/python3.12", "-B", str(Path(__file__).resolve()), tag]
(L/(tag+".command.json")).write_text(json.dumps({"argv": command, "cwd": str(L)}, indent=2) + "\n")
checked = {}

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def walk(value, project=None):
    if isinstance(value, dict):
        if "path" in value and "sha256" in value:
            path = Path(value["path"])
            path = path if path.is_absolute() else (L/project/"project"/path if project else L/path)
            assert sha(path) == value["sha256"], str(path)
            if "bytes" in value:
                assert path.stat().st_size == value["bytes"]
            checked[str(path)] = value["sha256"]
        for key, child in value.items():
            side = "installed" if key == "promotion_preimages" else "candidate" if key == "promotion_postimages" else project
            walk(child, side)
    elif isinstance(value, list):
        for child in value:
            walk(child, project)

rc = 0
with (L/(tag+".log")).open("x") as log:
    oldout, olderr = sys.stdout, sys.stderr
    sys.stdout = sys.stderr = log
    try:
        for name in ("result.json", "source-proof-manifest.json", "proof-manifest.json"):
            walk(json.loads((L/name).read_text()))
        result = json.loads((L/"result.json").read_text())
        assert result["status"] == "PROMOTE" and result["approaches"] == 1
        patch = (L/"promotion.patch").read_text()
        assert patch.startswith("*** Begin Patch\n") and patch.endswith("*** End Patch\n")
        assert patch.count("*** Update File: ") == patch.count("*** Add File: ") == 1
        body = patch.split("*** Add File: vendor/ngcc-opt-aarch64/kem-39/ntt128.c\n")[1].split("*** End Patch\n")[0]
        reconstructed = "".join(line[1:] + "\n" for line in body.splitlines())
        assert reconstructed == (L/"candidate/project/vendor/ngcc-opt-aarch64/kem-39/ntt128.c").read_text()
        manifest = {
            "status": "PROMOTE", "verified_referenced_identities": len(checked),
            "baseline_head": result["baseline_head"], "source_and_raw_hashes_verified": True,
            "promotion_add_file_exact": True,
            "verifier_correction": "Initial verifier treated repo-relative patch pre/postimages as lane-relative; corrected to installed/candidate project roots. No source, tests or timing changed.",
            "sealed_artifacts": {n: sha(L/n) for n in (
                "RESULT.md", "result.json", "promotion.patch", "source-proof-manifest.json",
                "proof-manifest.json", "final-artifacts.command.json", "final-artifacts.log",
                "final-artifacts.exit.json", "verify-handoff.py", "verify-handoff.command.json",
                "verify-handoff.log", "verify-handoff.exit.json")},
        }
        (L/"handoff-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        print("PASS all referenced identities and promotion new-file parity;", len(checked), "identities checked")
    except BaseException:
        rc = 1
        traceback.print_exc()
    finally:
        sys.stdout, sys.stderr = oldout, olderr
(L/(tag+".exit.json")).write_text(json.dumps({"exit": rc, "seconds": time.monotonic()-start}, indent=2) + "\n")
print("handoff verification", rc)
raise SystemExit(rc)
