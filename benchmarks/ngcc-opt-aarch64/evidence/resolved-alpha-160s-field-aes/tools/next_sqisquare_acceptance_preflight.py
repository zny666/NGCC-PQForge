"""Static acceptance routing and immutable original evidence sanity checks."""
import ast
import json
from pathlib import Path
import re
from next_pair import H, R, save, sha

names = ("next_sqisquare_prior_audit.py", "next_sqisquare_interface_preflight.py",
         "next_sqisquare_full_verify.py", "next_setup_sqisquare_window.py",
         "next_sqisquare_acceptance_preflight.py", "next_sqisquare_harness_preflight.py")
for name in names:
    ast.parse((H / name).read_text(), filename=name)
descriptor = json.loads((R / "vendor/ngcc-opt-aarch64/sign-25/implementation.json").read_text())
prior_path = H / "sqisquare-prior-evidence-audit.json"
prior = json.loads(prior_path.read_text())
assert prior["status"] == "PASS" and prior["profiles"] == 16 and prior["raw_records"] == 96
assert {r["parameter"] for r in prior["records"]} == set(descriptor["parameters"])
assert sha(prior["original_results"]) == prior["original_results_sha256"]
assert sha(prior["original_plan"]) == prior["original_plan_sha256"]
makefile = (R / "vendor/ngcc/sign-25/Makefile").read_text()
rules = (R / "vendor/ngcc/api/link_rules.mk").read_text()
assert "INCFLAGS_$(1) := -Isrc/$(1) -I$(API) $$(INC_$(1))" in rules
records = []
for parameter in descriptor["parameters"]:
    profile, encoding = parameter.removeprefix("SQISign2Dsquare-Level").split("_")
    origin = R / "vendor/ngcc/sign-25/Implementations/Reference_Implementation" / (
        "SQISign2Dsquare-Level" + profile)
    assert "$(eval $(call SQI2,SQISign2Dsquare-Level" + profile + "," in makefile
    assert encoding in ("compressed", "uncompressed")
    assert (origin / "fp.c").is_file()
    prefix = "src/" + parameter + "/"
    entry = descriptor["overrides"][parameter]
    assert set(entry["replace"]) == {prefix + "drng.c", prefix + "auxfunc.c"}
    assert not entry["add"] and not entry["include_dirs"] and not entry["defines"]
    api_path = origin / "sqisign/SIG_AlgorithmInstance.c"
    api = api_path.read_text()
    assert "protocols_sign(sn, sk, m, m_len_bytes);" in api
    assert "return protocols_verif(sn, pk, m, m_len_bytes) ? 0 : -1;" in api
    assert "sk_len_bytes != SECRETKEY_BYTES" in api
    assert "pk_len_bytes != PUBLICKEY_BYTES || sn_len_bytes != SIGNATURE_BYTES" in api
    assert "#define SEEDLEN (55)" in (origin / "drng.h").read_text()
    header = origin / "ec_arithmetic/include/fp_constants.h"
    n = int(re.search(r"#define NWORDS_FIELD (\d+)", header.read_text())[1])
    field = list((origin / "ec_arithmetic").glob("fp_p[0-9]*.c"))
    assert len(field) == 1
    for symbol in ("fp_inv", "fp_is_square", "fp_sqrt", "fp_half"):
        assert symbol in (origin / "fp.h").read_text()
    records.append(dict(parameter=parameter, profile=profile, encoding=encoding,
        words=n, replacement_suffix=prefix + "fp.c",
        original_api_sha256=sha(api_path), original_header_sha256=sha(header),
        original_field_sha256=sha(field[0])))
abi = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/abi8.S")
assert abi.is_file()
save(H / "sqisquare-acceptance-static-preflight.json", dict(
    status="PASS", parameters=16, records=records,
    helper_sha256={str(H / name): sha(H / name) for name in names},
    prior_evidence_audit_sha256=sha(prior_path), abi_source_sha256=sha(abi),
    compile_native_preflight_pending=True,
    full_candidate_acceptance_pending=True, performance_acceptance_pending=True))
print("SQISQUARE ACCEPTANCE STATIC PREFLIGHT PASS", len(names), 16, flush=True)
