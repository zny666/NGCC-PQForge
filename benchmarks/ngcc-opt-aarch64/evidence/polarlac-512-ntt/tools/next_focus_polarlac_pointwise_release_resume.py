"""Resume verified primitive gates after restoring build-module imports."""
import inspect
import json
import sys
import next_focus_polarlac_pointwise_release as release

sys.path.insert(0, str(release.R / "tools"))
original = release.pointwise

def pointwise(p, side):
    receipt = release.G / p / ("pointwise-" + side + ".json")
    if receipt.exists():
        rec = json.loads(receipt.read_text())
        assert rec["status"] == "PASS" and rec["module_sha256"] == release.sha(release.T.module(p, side))
        return
    original(p, side)

if __name__ == "__main__":
    text = inspect.getsource(release.main)
    assert text.count("T.frozen();G.mkdir()") == 1
    text = text.replace("T.frozen();G.mkdir()", "T.frozen();G.mkdir(exist_ok=True)")
    text = text.replace("(G/p).mkdir()", "(G/p).mkdir(exist_ok=True)")
    scope = dict(vars(release))
    scope["pointwise"] = pointwise
    exec(compile(text, __file__, "exec"), scope)
    scope["main"]()
