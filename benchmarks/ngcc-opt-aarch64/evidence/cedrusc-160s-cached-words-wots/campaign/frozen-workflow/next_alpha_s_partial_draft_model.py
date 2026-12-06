"""Apply independent guarded Alpha proof to both s-profile partial kernels."""
import json
import re
import sys
from next_pair import H, R, sha, save

name = sys.argv[1]
assert name in ("alpha160s", "alpha256s")
dest = H / (name + "-partial-draft")
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / ("CEDRUSALPHA-" + name[5:])
header = headers / "params" / ("params-cedrusa-sm3-" + name[5:] + ".h")
lengths = [int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}", header.read_text())[1].split(",")]
n, chains = (20, 30) if name == "alpha160s" else (32, 48)
assert len(lengths) == chains
limits = [v - 1 for v in lengths[::-1]]
script = H / "next_alpha256f_draft_model.py"
text = script.read_text().replace('dest=H/"alpha256f-draft"', 'dest=H/"' + name + '-partial-draft"')
text = text.replace("alpha256f", name).replace("Alpha256f", name).replace("ALPHA256F", name.upper())
text = text.replace("CEDRUSALPHA-256f", "CEDRUSALPHA-" + name[5:])
text = text.replace("draft-model-link-constants-corrected", "draft-model-link")
text = text.replace("n=32", f"n={n}")
text = text.replace("    steps=[(0,17,rng.randrange(18))[case%3] for _ in range(63)]",
                    "    steps=[(0,top,rng.randrange(top+1))[case%3] for top in " + repr(limits) + "]")
text = text.replace("63", str(chains))
exec(compile(text, str(script), "exec"), {"__name__": "__main__"})
proof = json.loads((dest / "draft-model-verification.json").read_text())
proof.update(parameter_header_sha256=sha(header),
             effective_chain_lengths=lengths[::-1],
             model_sha256=sha(H / "next_alpha_model.py"),
             verification_workflow_sha256=sha(script),
             model_link_tag="draft-model-link")
save(dest / "draft-model-verification.json", proof)
