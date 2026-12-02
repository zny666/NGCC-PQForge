#!/usr/bin/env python3
"""Add stage-only Rhyme diagnostics to an isolated source trial."""
import argparse
from pathlib import Path
from repair_sqi_cleanup import transform_function, replace_once


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    a = p.parse_args()
    for path in (a.source / "sign-22").glob("**/Reference_Implementation/Rhyme-SHAKE/*/src/sign.c"):
        def verify(body):
            body = replace_once(body, "if (unpack_sig(c_tilde, &z1, z_rest, sig, siglen) != 0)\n        return -1;",
                """int decode_rc = unpack_sig(c_tilde, &z1, z_rest, sig, siglen);
    if (decode_rc != 0) {
        fprintf(stderr, "RHYME_DIAG unpack=%d\\n", decode_rc);
        return -1;
    }""")
            body = body.replace("return -1;", '{ fprintf(stderr, "RHYME_DIAG verify_line=%d\\n", __LINE__); return -1; }')
            return body
        text = path.read_text()
        if "#include <stdio.h>" not in text:
            text = "#include <stdio.h>\n" + text
        path.write_text(transform_function(text, "crypto_sign_verify", verify))
    for path in (a.source / "sign-22").glob("**/Reference_Implementation/Rhyme-SHAKE/*/src/packing.c"):
        text = path.read_text()
        if "#include <stdio.h>" not in text:
            text = "#include <stdio.h>\n" + text
        text = replace_once(text,
            "if (decode_z(z1, z_rest, sig + 2 + CTILDEBYTES, total - 2 - CTILDEBYTES) != 0) return -1;",
            """int rc = decode_z(z1, z_rest, sig + 2 + CTILDEBYTES, total - 2 - CTILDEBYTES);
    if (rc) { fprintf(stderr, "RHYME_DIAG decode_z=%d\\n", rc); return -1; }""")
        path.write_text(text)


if __name__ == "__main__":
    main()
