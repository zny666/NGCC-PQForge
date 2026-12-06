"""Bind N64 draft guards and captured leaves to the independent integer model."""
import sys
from next_pair import H, budget

name = sys.argv[1]
assert name in ("alpha512f", "alpha512s")
script = H / "next_n48_s_draft_model.py"
text = script.read_text()
text = text.replace('assert name in ("cedrus384s", "alpha384s")',
                    'assert name in ("alpha512f", "alpha512s")')
text = text.replace('("CEDRUSALPHA-" if alpha else "CEDRUSC-") + "384s"',
                    '"CEDRUSALPHA-" + name[5:]')
text = text.replace('"alpha384s_batch" if alpha else "cedrusc_batch"', 'name + "_batch"')
text = text.replace('"alpha384s" if alpha else "cedrusc"', 'name')
text = text.replace("from next_n48_s_model import xof, leaf",
                    "from next_cedrus384_model import xof as raw_xof\n"
                    "from next_alpha_n64_model import leaf\n"
                    "def xof(message):\n    return raw_xof(message,64)")
text = text.replace("chains, n = len(limits), 48", "chains, n = len(limits), 64")
text = text.replace("ALPHA384_TEST_HOOKS", "ALPHA512_TEST_HOOKS")
text = text.replace('sha(H / "next_n48_s_model.py")',
                    'sha(H / "next_alpha_n64_model.py")')
text = text.replace('"alpha384s_leaf_capture" if alpha else "cedrusc_wots_leaf_capture"',
                    'name + "_leaf_capture"')
text = text.replace("initial_sig, limits, alpha)",
                    'initial_sig, limits, origin["bottom_tree_height"])')
text = text.replace("N48 S DRAFT MODEL PASS", "ALPHA N64 DRAFT MODEL PASS")
begin = text.index("lib = CT.CDLL")
text = text[:begin] + "with model_budget.slot():\n" + "".join(
    "    " + line for line in text[begin:].splitlines(keepends=True))
exec(compile(text, str(script), "exec"),
     {"__name__": "__main__", "model_budget": budget})
