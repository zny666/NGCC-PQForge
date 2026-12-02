#!/usr/bin/env python3
"""Validate PIKE compressed ciphertext invariants before pairing arithmetic."""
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
    path = root / "kem-31/Implementations/Implementations/src/pike/ref/pikex_compressed/pike_compressed.c"
    before = path.read_bytes()
    def decode(body):
        return replace_once(body, "    return 1;", """    /* The transmitted points are of full even order; x=0 is the
       order-two point and cannot be one of these inputs. */
    if (fp2_is_zero(&ct->xQpls_B) || fp2_is_zero(&ct->xPpls_AB))
        return 0;
    if (ct->hint_B[0] < 0 || ct->hint_B[1] < 0 ||
        ct->hint_AB[0] < 0 || ct->hint_AB[1] < 0)
        return 0;
    /* Montgomery curves A with A^2=4 are singular. */
    fp2_t four, square;
    fp2_set_one(&four);
    fp2_add(&four, &four, &four);
    fp2_add(&four, &four, &four);
    fp2_sqr(&square, &ct->EB_cof);
    if (fp2_is_equal(&square, &four)) return 0;
    fp2_sqr(&square, &ct->EAB_cof);
    if (fp2_is_equal(&square, &four)) return 0;
    /* Field decoding reduces values; reject alternate wire encodings. */
    unsigned char canonical[PIKE_COMPRESSED_CT_ENCODED_BYTES];
    if (!ct_encode(canonical, ct) ||
        memcmp(canonical, encoded_ct, sizeof(canonical)))
        return 0;
    return 1;""")
    after = transform_function(before.decode(), "ct_decode", decode).encode()
    backup = a.output / "before" / path.relative_to(root)
    if backup.exists():
        p.error("use a fresh receipt directory")
    backup.parent.mkdir(parents=True, exist_ok=True)
    backup.write_bytes(before)
    path.write_bytes(after)
    (a.output / "ledger.json").write_text(json.dumps({"changes": [{
        "path": str(path.relative_to(root)),
        "reason": "Reject invalid full-order points, singular curves and noncanonical ciphertexts",
        "before_sha256": hashlib.sha256(before).hexdigest(),
        "after_sha256": hashlib.sha256(after).hexdigest()}]}, indent=2) + "\n")
    print("Updated shared PIKE compressed ciphertext decoder")


if __name__ == "__main__":
    main()
