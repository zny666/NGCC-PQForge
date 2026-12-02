#!/usr/bin/env python3
"""Repair decoder scratch capacities and reject unsupported entropy symbols."""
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
        backup = a.output / "before" / path.relative_to(root)
        if backup.exists() or before == after:
            raise ValueError(f"fresh changed repair required: {path}")
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
        changes.append({"path": str(path.relative_to(root)), "reason": reason,
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})
    for path in (root / "kem-10/Implementations/Reference_Implementation").glob("*/src/qpoly.c"):
        def polynomial(text):
            def divide(body):
                body = replace_once(body, "  rbc_qpoly_init(&rtmp, a->degree);",
                                    "  rbc_qpoly_init(&rtmp, a->max_degree);")
                body = replace_once(body, "  rbc_qpoly_init(&s, a->degree - b->degree);",
                                    "  rbc_qpoly_init(&s, a->max_degree);")
                return replace_once(body, "    rbc_qpoly_mul2(t, b, s, capacity, i);",
                    """    /* The quotient monomial's actual degree can differ from the
       expected k-1 iteration bound on malformed received words. */
    rbc_qpoly_mul(t, b, s);""")
            return transform_function(text, "rbc_qpoly_left_div2", divide)
        edit(path, polynomial, "Use allocated scratch capacity and actual polynomial degrees on invalid words")
    for path in (root / "sign-22").glob("**/Reference_Implementation/*/*/src/encoding.c"):
        def coding(text):
            return replace_once(text, "            RansEncPutSymbol(&rans, &ptr, &T->esyms[hi]);",
                """            /* Parameter bounds can exceed the submitted table's
               highest bin. Let signing retry rather than indexing past it. */
            if (hi >= (uint32_t)T->nsym || !T->freq[hi]) {
                err = 1;
                break;
            }
            RansEncPutSymbol(&rans, &ptr, &T->esyms[hi]);""")
        edit(path, coding, "Return encoding failure for coefficients absent from submitted entropy tables")
    for directory in (root / "sign-26/Implementations").glob("sqisign2d_*"):
        path = directory / "src/hd/ref/hdx/theta_isogenies.c"
        def chain(text):
            text = replace_once(text, "void\ntheta_chain_comput_balanced", "int\ntheta_chain_comput_balanced")
            def body(b):
                b = replace_once(b, "    //assert(is_split);",
                    """    if (!is_split) {
        free(out->steps);
        out->steps = NULL;
        ibz_finalize(&a);
        ibz_finalize(&b);
        return 0;
    }""")
                return b + "\n    return 1;\n"
            return transform_function(text, "theta_chain_comput_balanced", body)
        edit(path, chain, "Require final isogeny codomain to split before hashing it")
        for header in directory.rglob("*.h"):
            if "void theta_chain_comput_balanced(" in header.read_text():
                edit(header, lambda t: replace_once(t, "void theta_chain_comput_balanced(",
                     "int theta_chain_comput_balanced("), "Expose chain validity to verifier")
        path = directory / "src/sqisigndim2/ref/sqisigndim2x/sign.c"
        def verify(text):
            def body(b):
                b = replace_once(b, "    theta_chain_comput_balanced(&isog,",
                                 "    int chain_valid = theta_chain_comput_balanced(&isog,")
                b = replace_once(b, "    hash_to_challenge(&check_vec_chall, &isog.codomain.E1, m, pk, l);",
                    """    if (!chain_valid) {
        verif = 0;
        goto cleanup_verification;
    }
    hash_to_challenge(&check_vec_chall, &isog.codomain.E1, m, pk, l);
    free(isog.steps);""")
                return replace_once(b, "    ibz_finalize(&tmp);",
                                    "cleanup_verification:\n    ibz_finalize(&tmp);")
            return transform_function(text, "protocols_verif", body)
        edit(path, verify, "Reject signatures with nonsplitting response chains and release successful chains")
    a.output.mkdir(parents=True, exist_ok=True)
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes}, indent=2) + "\n")
    print(f"Applied {len(changes)} decode-bound repairs")


if __name__ == "__main__":
    main()
