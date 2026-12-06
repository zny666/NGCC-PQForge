"""Record the shared-assembly HOLD decision and preserve every complete trial."""
import os
import json
os.environ["PQF_PHOENIX_ROUND"]="r34"
from next_pair import H,R,paths,sha,save

decisions={}
for name in ("phoenix128f","phoenix192f","phoenix256f","phoenix384f"):
    _,parameter,lane=paths(name)
    review=json.loads((lane/"timing-review.json").read_text())
    for gate in ("kat-parity.json","current-baseline-verification.json",
                 "reference-flags-parity.json","api-candidate-bound.json","api-current-bound.json"):
        assert json.loads((lane/gate).read_text())["status"]=="PASS"
    for path,digest in review["raw_sha256"].items(): assert sha(path)==digest
    workflow=json.loads((lane/"workflow-sha256.json").read_text())
    for filename,digest in workflow.items(): assert sha(lane/"workflow"/filename)==digest
    decisions[parameter]=dict(decision=review["decision"],
        incremental=review["statistics"]["wall"]["incremental_reduction_percent"],
        reference=review["statistics"]["wall"]["e2e_reduction_percent"],
        raw_sha256=review["raw_sha256"],complete_bounded_correctness=True)
assert any(r["decision"]=="HOLD" for r in decisions.values())
origin=json.loads((H/"phoenix-rename-draft/draft-origin.json").read_text())
assert sha(R/"vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S")==origin["source_sha256"]
save(H/"phoenix-rename-draft/shared-trial-decision.json",dict(status="HOLD",
    reason="Every affected profile must satisfy incremental wall mean/median >=1% and positive CPU gains; at least one profile failed.",
    profiles=decisions,workspace_theta_assembly_unchanged=True,
    source_sha256=origin["source_sha256"],no_main_publication=True))
print("SHARED RENAMING TRIAL HOLD; ALL FOUR COMPLETE",flush=True)
