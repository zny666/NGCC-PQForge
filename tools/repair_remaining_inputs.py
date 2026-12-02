#!/usr/bin/env python3
"""Repair validated entry-point invariants in isolated NGCC source copies."""
import argparse
import hashlib
import json
from pathlib import Path

from repair_sqi_cleanup import replace_once, transform_function


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    root = a.source.resolve()
    changes = []

    def edit(path, transform, reason):
        before = path.read_bytes()
        after = transform(before.decode()).encode()
        if before == after:
            raise ValueError(f"unchanged repair: {path}")
        backup = a.output / "before" / path.relative_to(root)
        if backup.exists():
            raise ValueError("use a fresh receipt directory")
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
        changes.append({"path": str(path.relative_to(root)), "reason": reason,
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})

    for path in (root / "sign-32/Implementations/Reference_Implementation").glob("*/SIG_AlgorithmInstance.c"):
        level = {"UVW-128": 1, "UVW-256": 2, "UVW-512": 3}[path.parent.name]
        def uvw(text):
            return transform_function(text, "sig_verify", lambda body: replace_once(
                body, "    uvw_public_key pk_obj;",
                """    uvw_param expected = uvw_param_from_level(PROFILE_LEVEL);
    unsigned char header[12];
    serialize_param(header, &expected);
    /* Check the compiled profile before using untrusted dimensions. */
    if (!pk || !sn || (!m && m_len_bytes) ||
        pk_len_bytes != pk_serialized_size(&expected) ||
        sn_len_bytes != sn_serialized_size(&expected) ||
        memcmp(pk, header, sizeof(header)) ||
        memcmp(sn, header, sizeof(header)))
        return -1;
    uvw_public_key pk_obj;""".replace("PROFILE_LEVEL", str(level))))
        edit(path, uvw, "Validate lengths and all six serialized dimensions before allocation")

    for path in (root / "sign-18").glob("**/Reference_Implementation/*/SIG_AlgorithmInstance.c"):
        def origami(text):
            old = """    if (ORIGAMI_NAMESPACE(sign)(&skx, sn, digest, BYTES_DIGEST, salt) != 0) {
        ORIGAMI_NAMESPACE(sk_free)(&skx);
        return -4;
    }"""
            new = """    /* A tail zone with no fresh known variables can remain rank-deficient
       for a fixed salt. Restart the complete solve with fresh public salt. */
    int signed_ok = 0;
    for (unsigned retry = 0; retry < 128; ++retry) {
        if (ORIGAMI_NAMESPACE(sign)(&skx, sn, digest, BYTES_DIGEST, salt) == 0) {
            signed_ok = 1;
            break;
        }
        if (get_random_number(&drng_algorithm, salt, BYTES_SALT * 8ULL) != 0)
            break;
    }
    if (!signed_ok) {
        ORIGAMI_NAMESPACE(sk_free)(&skx);
        return -4;
    }"""
            return replace_once(text, old, new)
        edit(path, origami, "Restart all zones with a new salt after rank-deficient tail exhaustion")

    for path in (root / "sign-26/Implementations").glob("sqisign2d_*/src/sqisign.c"):
        def sqi(text):
            return transform_function(text, "sqisign_verify", lambda body: replace_once(
                body, "    valid = protocols_verif(&sigt, &pkt, m, (size_t)mlen);",
                """    /* Decoding reduces scalars and field elements; require the unique
       wire encoding before verifying the decoded mathematical object. */
    unsigned char canonical[SIGNATURE_LEN];
    if (sig[SIGNATURE_LEN - 1] > 1) {
        secret_sig_finalize(&sigt);
        public_key_finalize(&pkt);
        return 1;
    }
    signature_encode(canonical, &sigt);
    valid = memcmp(canonical, sig, SIGNATURE_LEN) == 0;
    if (valid)
        valid = protocols_verif(&sigt, &pkt, m, (size_t)mlen);"""))
        edit(path, sqi, "Reject noncanonical field/scalar encodings before mathematical verification")

    for directory in (root / "sign-27/Implementations/Reference_Implementation").glob("*/sqisigntriangle"):
        path = directory / "src/verification/ref/lvlx/encode_verification.c"
        def triangle(text):
            def decode(body):
                body = replace_once(body, "    assert(e_rsp >= 3 && e_rsp <= TORSION_EVEN_POWER);",
                    """    if (e_rsp < 3 || e_rsp > TORSION_EVEN_POWER) {
        ibz_finalize(&q);
        return NULL;
    }""")
                body = replace_once(body, "    assert(valid_curve);",
                    "    if (!valid_curve) { ibz_finalize(&q); return NULL; }")
                return body.replace("    assert(ok);",
                                    "    if (!ok) { ibz_finalize(&q); return NULL; }")
            text = transform_function(text, "compressed_aux_basis_from_bytes", decode)
            text = replace_once(text, "void\nnew_signature_from_bytes", "int\nnew_signature_from_bytes")
            text = replace_once(text, "    compressed_aux_basis_from_bytes(sig, basis_enc);",
                                "    if (!compressed_aux_basis_from_bytes(sig, basis_enc)) return 0;")
            return transform_function(text, "new_signature_from_bytes",
                                      lambda body: body + "\n    return 1;\n")
        edit(path, triangle, "Propagate invalid response width, curve and basis as decode failure")
        for header in directory.rglob("*.h"):
            text = header.read_text()
            if "void new_signature_from_bytes" in text:
                edit(header, lambda s: replace_once(s, "void new_signature_from_bytes",
                     "int new_signature_from_bytes"), "Expose signature decode success to API")
        path = directory / "src/sqisign.c"
        def api(text):
            text = replace_once(text, "    new_signature_from_bytes(&sigt, sm);",
                                "    if (!new_signature_from_bytes(&sigt, sm)) { *mlen = 0; return 1; }")
            return replace_once(text, "    new_signature_from_bytes(&sigt, sig);",
                                "    if (!new_signature_from_bytes(&sigt, sig)) return 1;")
        edit(path, api, "Return invalid signature instead of aborting on untrusted decode")
    a.output.mkdir(parents=True, exist_ok=True)
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes}, indent=2) + "\n")
    print(f"Applied {len(changes)} entry-point repairs")


if __name__ == "__main__":
    main()
