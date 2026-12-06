"""Parent verifies the source-bound BiT512 campaign and recomputes raw stats."""
import hashlib
import json
from pathlib import Path
import re
import sys
H=Path(__file__).resolve().parent
L=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/bit512-breadth-r11")
S=L/"sealed"
sys.path.insert(0,str(H.parent/"breadth-r06"))
from review_api_samples import review
def load(p): return json.loads(p.read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for n,d in load(S/"FINAL-BINDING.json")["files"].items(): assert sha(S/n)==d,n
proof=load(S/"proof-manifest.json")
for n,d in proof["files"].items(): assert sha(S/n)==d,n
for n,d in proof["cache_binary_identities"].items(): assert sha(Path(n))==d,n
assert sha(L/"head.tar")==proof["archive_sha256"]
result=load(S/"result.json")
assert result["decision"]=="PROMOTE"
receipt=load(Path(result["accepted_build_path"]))
for n,d in result["inputs_sha256"].items(): assert sha(Path(receipt["source_snapshot"])/n)==d,n
asm=(L/"candidate/project/vendor/ngcc-opt-aarch64/sign-02/asm/butterfly512.S").read_text()
code=re.sub(r"//[^\n]*","",asm)
assert not re.search(r"\b(?:sp|bl|blr|[xw](?:18|19|2[0-9]))\b|\bv(?:[89]|1[0-5])\.",code)
assert all(x in asm for x in ("smull","smull2","umull","umull2","sshr","3876559873","25601"))
full=load(L/"full-binding.json")
assert full["formal_checksum_samples_bound"]==180 and full["arithmetic"]["radix"]==1<<32
assert full["sizes"]=={"pk":5824,"sk":7488,"sig":7474}
paths={s:[str(L/f"formal-{s}-{b}.json") for b in range(3)] for s in ("installed","candidate")}
timing=review("sign-02","BiT-512",paths,("keygen","sign","verify"))
assert timing["parent_timing_gate"]=="PASS"
for clock in ("wall","cpu"):
    for side in paths:
        for key in ("mean","median"):
            assert abs(timing["statistics"][clock][side]["end_to_end"][key+"_us"]*1000-result["statistics_ns"][clock][side]["end_to_end"][key+"_ns"])<1e-6
timing.update(decision="PROMOTE",parent_source_gate="PASS",parent_evidence_gate="PASS",
    parent_correctness_gate="PENDING_NATIVE_PARENT",libraries=result["libraries"],
    accepted_build_path=result["accepted_build_path"],accepted_overlay_sha256=result["inputs_sha256"],
    patch_outputs_sha256=result["patch_outputs_sha256"],result_sha256=sha(S/"result.json"),
    limitations=result["limitations"])
(H/"bit512-parent-review.json").write_text(json.dumps(timing,indent=2)+"\n")
print("PASS BiT512 parent source and raw statistics; ordinary rebuild pending")
