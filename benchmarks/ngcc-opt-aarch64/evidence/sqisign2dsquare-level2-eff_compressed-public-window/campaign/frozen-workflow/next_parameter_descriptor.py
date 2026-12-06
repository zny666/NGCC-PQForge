"""Preserve disjoint published profile overrides with strict selected guards."""
import copy
import json
from pathlib import Path


def merge(accepted, baseline, current, parameter):
    global_part = lambda config: {k: v for k, v in config.items() if k != "overrides"}
    assert global_part(accepted) == global_part(baseline) == global_part(current)
    assert set(accepted["overrides"]) == set(baseline["overrides"]) == set(current["overrides"])
    assert parameter in accepted["overrides"]
    assert current["overrides"][parameter] == baseline["overrides"][parameter]
    for other in baseline["overrides"]:
        if other != parameter:
            assert accepted["overrides"][other] == baseline["overrides"][other]
    result = copy.deepcopy(current)
    result["overrides"][parameter] = copy.deepcopy(accepted["overrides"][parameter])
    preserved = [p for p in accepted["overrides"] if p != parameter and
                 accepted["overrides"][p] != result["overrides"][p]]
    return result, preserved


def published_profile(root, identity, parameter, override):
    rel = f"vendor/ngcc-opt-aarch64/{identity}/implementation.json"
    for path in (root / "benchmarks/ngcc-opt-aarch64/evidence").glob("*/publication.json"):
        publication = json.loads(path.read_text())
        if (publication.get("candidate_id"), publication.get("parameter")) != (identity, parameter):
            continue
        if publication.get("decision") != "PROMOTE":
            continue
        descriptor = path.parent / "candidate/source" / rel
        if not descriptor.exists():
            continue
        from next_pair import sha
        if sha(descriptor) != publication.get("accepted_source_inputs_sha256", {}).get(rel):
            continue
        config = json.loads(descriptor.read_text())
        if config["overrides"][parameter] != override:
            continue
        gate = path.parent / "campaign/parent-verification.json"
        if gate.exists() and json.loads(gate.read_text())["status"] == "PASS":
            return str(path)
    raise AssertionError((identity, parameter, "unverified other-profile descriptor"))


def published_compiled_source(root, identity, selected_parameter, rel, digest):
    for path in (root / "benchmarks/ngcc-opt-aarch64/evidence").glob("*/publication.json"):
        publication = json.loads(path.read_text())
        if publication.get("candidate_id") != identity or publication.get("parameter") == selected_parameter:
            continue
        if publication.get("decision") != "PROMOTE":
            continue
        if publication.get("accepted_source_inputs_sha256", {}).get(rel) != digest:
            continue
        gate = path.parent / "campaign/parent-verification.json"
        closure = path.parent / "campaign/dependency-closure.json"
        if not gate.exists() or not closure.exists() or json.loads(gate.read_text())["status"] != "PASS":
            continue
        dependencies = json.loads(closure.read_text())
        if any(Path(p).as_posix().endswith("/" + rel) and value == digest
               for p, value in dependencies.items()):
            return str(path)
    raise AssertionError((rel, "unverified added other-profile compiled source"))
