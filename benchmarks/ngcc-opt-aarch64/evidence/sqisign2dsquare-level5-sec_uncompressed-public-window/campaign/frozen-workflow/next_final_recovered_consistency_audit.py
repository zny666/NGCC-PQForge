"""Use the original read-only audit with an explicit recovered-owner path."""
import ast
import json
from pathlib import Path

H = Path(__file__).resolve().parent


def main():
    source = H / "next_final_consistency_audit.py"
    text = source.read_text()
    old = '"final-report-exit-continuation/summary.json"'
    new = '"final-report-recovery-01/summary.json"'
    assert text.count(old) == 1
    recovered = json.loads((H / "final-report-recovery-01/summary.json").read_text())
    assert recovered["status"] == "PASS" and recovered["original_failures_preserved"]
    import hashlib
    assert all(hashlib.sha256(Path(path).read_bytes()).hexdigest() == digest
               for path, digest in recovered["original_owner_records"].items())
    modified = text.replace(old, new)
    ast.parse(modified)
    print("AUDIT OWNER: final-report-recovery-01; original failed owner preserved", flush=True)
    exec(compile(modified, str(source), "exec"),
         {"__name__": "__main__", "__file__": str(source)})


if __name__ == "__main__":
    main()
