"""Promote the shared compact assembly only after every affected profile passes."""
import json
from next_pair import paths
from next_publish import publish

names=("phoenix128f","phoenix192f","phoenix256f","phoenix384f")
for name in names:
    _,_,lane=paths(name)
    assert lane.name.endswith(("r26","r28","r34"))
    assert json.loads((lane/"timing-review.json").read_text())["decision"]=="PROMOTE"
    for filename in ("current-baseline-verification.json","parent-verification.json",
                     "reference-flags-parity.json","kat-parity.json",
                     "api-candidate-bound.json","api-parent-bound.json"):
        assert json.loads((lane/filename).read_text())["status"]=="PASS"
for name in names: publish(name)
print("PHOENIX FOUR-PROFILE PUBLICATION PASS",flush=True)
