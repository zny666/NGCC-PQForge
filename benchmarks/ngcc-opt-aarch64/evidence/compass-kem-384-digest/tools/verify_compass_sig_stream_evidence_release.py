"""Bind sealed COMPASS stream KATs to the submitted canonical SHA256 manifest."""
import gzip
import hashlib
from pathlib import Path
from verify_compass_sig_stream_evidence import WORKFLOW, OPS, SIDES, sha, load, summarize, recompute
from verify_compass_sig_stream_evidence import validate as validate_samples


def canonical(content):
    lines = (line.rstrip(b"\r \t") for line in content.split(b"\n"))
    return hashlib.sha256(b"".join(line+b"\n" for line in lines if line)).hexdigest()


def validate(directory, workflow=WORKFLOW, previous_validator=None):
    d = Path(directory)
    result = validate_samples(d, workflow=workflow, previous_validator=previous_validator)
    a = load(d/"acceptance.json")
    assert a["submitted_kat_binding"] == "canonical-strict-manifest"
    assert sha(d/"submitted-kat/kat.sha256") == a["submitted_manifest_sha256"]
    records = {}
    for line in (d/"submitted-kat/kat.sha256").read_text().splitlines():
        digest, mode, label = line.split()
        assert mode == "strict"
        records[label] = digest
    p = load(d/"publication.json")["parameter"]
    for name in a["full_kat_sha256"]:
        content = gzip.decompress((d/"generated-kat/shared"/(name+".gz")).read_bytes())
        assert canonical(content) == records[p+"/"+name] == a["canonical_kat_sha256"][name]
    for side in ("parent", "main"):
        abi = load(d/side/"sampler-abi.json")
        assert abi["status"] == "PASS" and abi["module_sha256"] == a["modules"][side]
    screen = load(d/"screen.json")
    assert screen["status"] == "PASS"
    return result


if __name__ == "__main__":
    import json
    import sys
    print(json.dumps(validate(sys.argv[1]), indent=2))
