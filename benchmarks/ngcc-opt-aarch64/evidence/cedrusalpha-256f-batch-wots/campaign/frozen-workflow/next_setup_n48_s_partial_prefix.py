"""Stage a guarded partial-group refinement after N48 s prefix acceptance."""
import json
import sys
from next_pair import H, paths, sha

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
alpha = name.startswith("alpha")
_, _, lane = paths(name)
assert lane.name.endswith("r53" if alpha else "r52")
draft = H / (name + "-partial-prefix-draft")
origin = json.loads((draft / "draft-origin.json").read_text())
proof = json.loads((draft / "draft-model-verification.json").read_text())
assert proof["status"] == "PASS"
assert proof["source_sha256"] == origin["kernel_sha256"]
assert proof["model_sha256"] == sha(H / "next_n48_s_model.py")
assert proof["parameter_header_sha256"] == sha(origin["parameter_header"])
assert proof["model_link_tag"] == "draft-model-link"
script = H / ("next_setup_alpha384_prefix.py" if alpha else "next_setup_cedrus384_prefix.py")
text = script.read_text().replace("384f", "384s").replace("384F", "384S")
text = text.replace("-prefix-draft", "-partial-prefix-draft")
text = text.replace("r47", "r53").replace("r44", "r52")
text = text.replace("r42", "r49").replace("r41", "r48")
text = text.replace("384s-batch-wots", "384s-leaf-prefix-wots")
text = text.replace("Reuse invariant secret/address and public/address first blocks in a WOTS leaf.",
                    "Stage partial active groups locally and omit unused N48 counter pairs.")
text = text.replace("Reuse the invariant first message block within one WOTS leaf.",
                    "Stage partial active groups locally and omit unused N48 counter pairs.")
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
