"""Stage one accepted 384s kernel's proven invariant-prefix refinement."""
import json
import sys
from next_pair import H, R, paths, sha

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
alpha = name.startswith("alpha")
identity, parameter, lane = paths(name)
assert lane.name.endswith("r49" if alpha else "r48")
draft = H / (name + "-prefix-draft")
origin = json.loads((draft / "draft-origin.json").read_text())
proof = json.loads((draft / "draft-model-verification.json").read_text())
assert proof["status"] == "PASS"
assert proof["model_sha256"] == sha(H / "next_n48_s_model.py")
assert proof["parameter_header_sha256"] == sha(origin["parameter_header"])
assert proof["model_link_tag"] == "draft-model-link"
headers = R / "vendor/ngcc" / identity / "Implementations/Reference_Implementation" / parameter
assert origin["offset_header_sha256"] == sha(headers / "sm3_offsets.h")
script = H / ("next_setup_alpha384_prefix.py" if alpha else "next_setup_cedrus384_prefix.py")
text = script.read_text().replace("384f", "384s").replace("384F", "384S")
text = text.replace("r47", "r49").replace("r44", "r48")
text = text.replace("r42", "r46").replace("r41", "r45")
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
