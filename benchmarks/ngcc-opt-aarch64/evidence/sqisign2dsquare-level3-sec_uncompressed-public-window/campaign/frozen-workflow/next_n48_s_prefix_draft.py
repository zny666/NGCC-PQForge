"""Adapt the independently verified leaf-prefix transformation to N48 s."""
import json
import sys
from next_pair import H, R, sha, save

name = sys.argv[1]
assert name in ("cedrus384s", "alpha384s")
alpha = name.startswith("alpha")
original = H / (name + "-draft")
stem = "alpha384s_batch" if alpha else "cedrusc_batch"
proof = json.loads((original / "draft-model-verification.json").read_text())
origin = json.loads((original / "draft-origin.json").read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(original / (stem + ".c"))
assert proof["model_sha256"] == sha(H / "next_n48_s_model.py")
script = H / ("next_alpha384_prefix_draft.py" if alpha else "next_cedrus384_prefix_draft.py")
text = script.read_text().replace("384f", "384s").replace("384F", "384S")
text = text.replace("r42", "r46").replace("r41", "r45")
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
dest = H / (name + "-prefix-draft")
updated = json.loads((dest / "draft-origin.json").read_text())
updated.update(parameter_header=origin["parameter_header"],
               parameter_header_sha256=sha(origin["parameter_header"]),
               effective_chain_lengths=origin["effective_chain_lengths"],
               transformation_source=str(script),
               transformation_sha256=sha(script))
save(dest / "draft-origin.json", updated)
print("N48 S PREFIX DRAFT READY", name, flush=True)
