"""Prove N64 CEDRUSC partial staging and all leaf endpoints independently."""
import sys
from next_pair import H, budget

name = sys.argv[1]
assert name in ("cedrus512f","cedrus512s")
script = H / "next_n48_s_draft_model.py"
text = script.read_text()
text = text.replace('assert name in ("cedrus384s", "alpha384s")',
                    'assert name in ("cedrus512f","cedrus512s")')
text = text.replace('("CEDRUSALPHA-" if alpha else "CEDRUSC-") + "384s"',
                    '"CEDRUSC-" + name[6:]')
text = text.replace('else "draft"\n',
                    'else ("partial-draft" if name=="cedrus512f" else "singleton-draft")\n')
text = text.replace('"partial-prefix-draft")',
                    '"partial-prefix-draft", "partial-draft", "singleton-draft")')
text = text.replace("from next_n48_s_model import xof, leaf",
                    "from next_cedrus384_model import xof as raw_xof\n"
                    "from next_cedrus_n64_model import leaf\n"
                    "def xof(message):\n    return raw_xof(message,64)")
text = text.replace("chains, n = len(limits), 48", "chains, n = len(limits), 64")
text = text.replace('sha(H / "next_n48_s_model.py")',
                    'sha(H / "next_cedrus_n64_model.py")')
text = text.replace("initial_sig, limits, alpha)",
                    'initial_sig, limits, origin["bottom_tree_height"])')
text = text.replace("N48 S DRAFT MODEL PASS", "CEDRUS N64 DRAFT MODEL PASS")
begin = text.index("lib = CT.CDLL")
text = text[:begin] + "with model_budget.slot():\n" + "".join(
    "    " + line for line in text[begin:].splitlines(keepends=True))
exec(compile(text, str(script), "exec"),
     {"__name__": "__main__", "model_budget": budget})
