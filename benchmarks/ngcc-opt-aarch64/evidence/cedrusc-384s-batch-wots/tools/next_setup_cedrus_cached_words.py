"""Stage the guarded leaf-word cache on the accepted N20 source."""
import json
import shutil
from next_pair import H, C, paths, sha

_, _, lane = paths("cedrus160f")
assert lane.name.endswith("r58")
draft = H / "cedrus160f-cached-words-draft"
proof = json.loads((draft / "cached-model-verification.json").read_text())
origin = json.loads((draft / "draft-origin.json").read_text())
assert proof["status"] == "PASS" and proof["cached_kernel_guard_alias_cases"] == 40
assert proof["guarded_batch_cases"] == 160 and proof["captured_leaves"] == 8
assert proof["model_tag"] == "cached"
assert proof["model_sha256"] == sha(H / "next_cedrus_model.py")
assert proof["parameter_header_sha256"] == sha(origin["parameter_header"])
assert proof["source_sha256"] == origin["kernel_sha256"]
assert json.loads((C / "cedrus160f-breadth-r29/prior-raw-preservation.exit.json").read_text())["exit"] == 0
script = H / "next_setup_cedrus_packed.py"
text = script.read_text().replace("r32", "r58")
text = text.replace("cedrus160-packed-draft", "cedrus160f-cached-words-draft")
text = text.replace("packed-model", "cached-model")
text = text.replace("Pack fixed N20 message directly into SM3 words; unchanged four-lane scheduler.",
                    "Cache seed/address words during full four-chain leaf rounds; update hash byte and value words.")
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
if origin["initial_shape_attempt_preserved"]:
    shutil.copytree(draft / "initial-shape-attempt", lane / "initial-shape-attempt")
