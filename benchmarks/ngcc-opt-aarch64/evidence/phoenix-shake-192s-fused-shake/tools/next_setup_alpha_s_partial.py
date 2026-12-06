"""Freeze an accepted Alpha s kernel and stage only its partial batch C."""
import json
import sys
from next_pair import H, R, paths, sha, save

name = sys.argv[1]
assert name in ("alpha160s", "alpha256s")
identity, parameter, lane = paths(name)
assert lane.name.endswith("r50" if name == "alpha160s" else "r51")
draft = H / (name + "-partial-draft")
proof = json.loads((draft / "draft-model-verification.json").read_text())
header = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / parameter / "params" / ("params-cedrusa-sm3-" + name[5:] + ".h")
assert proof["status"] == "PASS" and proof["model_sha256"] == sha(H / "next_alpha_model.py")
assert proof["parameter_header_sha256"] == sha(header)
assert proof["model_link_tag"] == "draft-model-link"
script = H / "next_setup_alpha384_prefix.py"
text = script.read_text().replace("384f", name[5:]).replace("384F", name[5:].upper())
text = text.replace("-prefix-draft", "-partial-draft")
text = text.replace("r47", "r50" if name == "alpha160s" else "r51")
text = text.replace("r42", "r36" if name == "alpha160s" else "r37")
text = text.replace('assert sha(headers / "sm3_offsets.h") == origin["offset_header_sha256"]\n', "")
text = text.replace("Reuse invariant secret/address and public/address first blocks in a WOTS leaf.",
                    "Execute partial groups of two and three with local inactive lanes.")
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
record = json.loads((lane / "frozen-inputs.json").read_text())
record["note"] = "Sparse single-kernel snapshot after original Alpha s acceptance; independent guarded partial-group proof."
save(lane / "frozen-inputs.json", record)
