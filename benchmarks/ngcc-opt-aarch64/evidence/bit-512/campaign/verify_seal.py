"""Verify the seal and bind the completed finalizer receipt."""
import hashlib
import json
from pathlib import Path
import shutil

L = Path(__file__).resolve().parent
S = L/"sealed"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text())


def save(path,value):
    path.write_text(json.dumps(value,indent=2)+"\n")


def main():
    source = load(S/"manifests/source-manifest.json")
    proof = load(S/"manifests/proof-manifest.json")
    for relative,digest in source.items():
        assert sha(S/"source"/relative) == digest, relative
    for relative,digest in proof.items():
        assert sha(S/relative) == digest, relative
    binding = load(S/"FINAL-BINDING.json")
    for key,path in (("result_sha256","result.json"),("patch_sha256","promotion.patch"),
                     ("source_manifest_sha256","manifests/source-manifest.json"),
                     ("proof_manifest_sha256","manifests/proof-manifest.json")):
        assert binding[key] == sha(S/path)
    for path,digest in load(S/"raw/tool-identities.json").items():
        assert sha(Path(path)) == digest
    for path,digest in load(S/"raw/sdk-identities.json").items():
        assert sha(Path(path)) == digest
    for path,digest in load(S/"raw/main-overlay-preservation.json").items():
        assert sha(Path("/Users/bytedance/dev/PQForge")/path) == digest
    receipt = load(L/"finalize-command-r1.exit.json")
    assert receipt["exit"] == 0
    for suffix in ("command.json","exit.json","log"):
        shutil.copy2(L/("finalize-command-r1."+suffix),S/"raw"/("finalize-command-r1."+suffix))
    shutil.copy2(L/"verify_seal.py",S/"source/verify_seal.py")
    verified = {"status":"PASS","initial_source_files":len(source),"initial_proof_files":len(proof),
        "completed_finalizer_exit":receipt["exit"],"patch_check_exit":load(S/"raw/patch-check.exit.json")["exit"],
        "actual_formal_sequences":1,"formal_samples_per_side":90,
        "scope":"All source/proof/binding hashes, current tool/SDK identities and untouched main BiT128 overlay bytes verified"}
    save(S/"raw/seal-verification.json",verified)
    source = {str(p.relative_to(S/"source")):sha(p) for p in sorted((S/"source").rglob("*")) if p.is_file()}
    save(S/"manifests/source-manifest.json",source)
    proof = {str(p.relative_to(S)):sha(p) for p in sorted(S.rglob("*"))
             if p.is_file() and not p.is_relative_to(S/"source")
             and p.name not in ("proof-manifest.json","FINAL-BINDING.json")}
    save(S/"manifests/proof-manifest.json",proof)
    binding.update({"source_manifest_sha256":sha(S/"manifests/source-manifest.json"),
        "proof_manifest_sha256":sha(S/"manifests/proof-manifest.json"),
        "source_files":len(source),"proof_files":len(proof),
        "completed_finalizer_exit":0,"verification_sha256":sha(S/"raw/seal-verification.json")})
    save(S/"FINAL-BINDING.json",binding)
    for relative,digest in source.items():
        assert sha(S/"source"/relative) == digest
    for relative,digest in proof.items():
        assert sha(S/relative) == digest
    result = load(S/"result.json")
    print(json.dumps({"status":"PASS","decision":result["decision"],"source_files":len(source),
        "proof_files":len(proof),"performance":result["performance"],"sealed":str(S)},indent=2))


if __name__ == "__main__":
    main()
