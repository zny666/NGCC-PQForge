"""Exercise real frozen descriptors for isolated publication and conflicts."""
import copy
import json
from pathlib import Path
from next_parameter_descriptor import merge

lane = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/cedrus384f-breadth-r41")
rel = "vendor/ngcc-opt-aarch64/sign-03/implementation.json"
baseline = json.loads((lane / "installed/project" / rel).read_text())
accepted = json.loads((lane / "candidate/project" / rel).read_text())
parameter, other = "CEDRUSC-384f", "CEDRUSC-384s"
current = copy.deepcopy(baseline)
current["overrides"][other]["replace"]["src/CEDRUSC-384s/wotsx1.c"] = "private/384s/cedrusc_batch.c"
current["overrides"][other]["include_dirs"].append("private/384s")
before = copy.deepcopy((accepted, baseline, current))
unchanged, unchanged_peers = merge(accepted, baseline, baseline, parameter)
assert unchanged == accepted and unchanged_peers == []
result, preserved = merge(accepted, baseline, current, parameter)
assert result["overrides"][parameter] == accepted["overrides"][parameter]
assert result["overrides"][other] == current["overrides"][other]
assert preserved == [other]
assert (accepted, baseline, current) == before

# An already-staged C-only refinement retains a subsequently published profile.
result, preserved = merge(baseline, baseline, accepted, "CEDRUSC-160s")
assert result == accepted and preserved == [parameter]

for corruption in ("selected", "global", "unrelated_candidate"):
    trial, main = copy.deepcopy(accepted), copy.deepcopy(current)
    if corruption == "selected":
        main["overrides"][parameter] = copy.deepcopy(accepted["overrides"][parameter])
    elif corruption == "global":
        main["assembly"].append("asm/unverified.S")
    else:
        trial["overrides"]["CEDRUSC-160s"]["include_dirs"].append("unverified")
    try:
        merge(trial, baseline, main, parameter)
    except AssertionError:
        pass
    else:
        raise AssertionError(corruption + " conflict was accepted")
print("DESCRIPTOR PASS: preserve disjoint profiles and reject three conflict classes", flush=True)
