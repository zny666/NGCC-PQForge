#!/usr/bin/env python3
"""Release owned SQI reference scratch buffers without changing arithmetic."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def transform_function(text, name, transform):
    match = re.search(r"\b" + re.escape(name) + r"\s*\([^;]*?\)\s*\{", text)
    if not match:
        raise ValueError(f"missing function: {name}")
    start = match.end()
    end, depth = start, 1
    while depth:
        depth += (text[end] == "{") - (text[end] == "}")
        end += 1
    return text[:start] + transform(text[start:end - 1]) + text[end - 1:]


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"expected one cleanup site: {old!r}")
    return text.replace(old, new, 1)


def add_finalizer(body, statement, marker=None, after=False, indent="    "):
    if statement in body:
        raise ValueError("integer cleanup has already been applied")
    if marker:
        replacement = (marker + "\n" + indent + statement if after else
                       statement + "\n" + indent + marker)
        return replace_once(body, marker, replacement)
    return body + "\n    " + statement + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--integer-only", action="store_true", help="Apply integer cleanup after the scratch cleanup")
    a = p.parse_args()
    root = a.source.resolve()
    a.output.mkdir(parents=True, exist_ok=True)
    changes = []
    pending = []
    directories = sorted((root / "sign-25/Implementations/Reference_Implementation").glob("SQISign2Dsquare-*"))
    if len(directories) != 8:
        p.error("expected eight SQI reference directories")
    for directory in directories:
        def edit(filename, operations):
            path = directory / filename
            before = path.read_bytes()
            text = before.decode()
            for name, transform in operations:
                text = transform_function(text, name, transform)
            after = text.encode()
            if before == after:
                raise ValueError(f"unchanged file: {path}")
            relative = path.relative_to(root)
            backup = a.output / "before" / relative
            if backup.exists():
                raise ValueError("use a new output directory for each repair")
            pending.append((path, backup, before, after))
            changes.append({
                "path": str(relative), "reason": "Release locally owned scratch and completed chains",
                "before_sha256": hashlib.sha256(before).hexdigest(),
                "after_sha256": hashlib.sha256(after).hexdigest(),
            })

        def release(*names):
            def apply(body):
                if any(re.search(r"\bfree\(\s*" + re.escape(n) + r"\s*\)", body) for n in names):
                    raise ValueError("scratch cleanup has already been applied")
                return body + "\n    " + " ".join(f"free({n});" for n in names) + "\n"
            return apply

        if not a.integer_only:
            edit("isog_chains.c", [
                ("ec_eval_even_optimal_strategy", release("SPLITTING_POINTS", "XDBLs")),
                ("ec_eval_even_balanced_strategy", release("splits", "todo")),
                ("ec_eval_three_optimal_strategy", release("SPLITTING_POINTS", "XTPLs")),
                ("ec_eval_three_balanced_strategy", release("splits", "todo")),
            ])
            edit("biextension.c", [
                (name, lambda body: replace_once(body, "return ok;",
                 "free(pows_f); free(pows_g);\n    return ok;"))
                for name in ("fp2_dlog_2e", "fp2_dlog_3e")
            ])
            edit("theta_isogenies.c", [
                ("theta_chain_comput_strategy_test", release("points1", "points2", "Q1", "Q2", "level")),
                ("theta_chain_comput_strategy_faster_no_eval",
                 release("steps", "points1", "points2", "Q1", "Q2", "level")),
            ])
            edit("sqisign/keygen.c", [
                ("protocols_keygen_internal", release("isog.steps")),
            ])
        sign_operations = [] if a.integer_only else [
            ("commit", release("isog.steps")),
            ("auxiliary_path", lambda body: replace_once(body, "return 1;",
             "free(isog.steps);\n    return 1;")),
            ("protocols_sign_internal", lambda body: replace_once(
             body, "sig->E_chall = E_chall;\n#endif",
             "sig->E_chall = E_chall;\n        free(isog.steps);\n#endif")),
        ]
        sign_operations += [
            ("sample_response", lambda body: add_finalizer(
                body, "quat_alg_elem_finalize(&quat_temp);", "return found;")),
            ("auxiliary_path", lambda body: replace_once(
                body, "if (!found)\n        return 0;",
                "if (!found) {\n"
                "        ibz_finalize(&temp); ibz_finalize(&pow3);\n"
                "        ibz_vec_2_finalize(&vec); ibz_mat_2x2_finalize(&mat_temp);\n"
                "        quat_alg_elem_finalize(&mu); quat_alg_elem_finalize(&mu_bar);\n"
                "        return 0;\n    }")),
        ]
        edit("sqisign/sign.c", sign_operations)
        edit("pack.c", [
            ("secret_key_from_bytes", lambda body: add_finalizer(
                body, "ibz_finalize(&norm);", "quat_alg_elem_finalize(&gen);",
                after=True, indent="        ")),
        ])
        edit("id2iso.c", [
            ("endomorphism_application_even_basis", lambda body: add_finalizer(body, "ibz_finalize(&tmp);")),
        ])
    for path, backup, before, after in pending:
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
    (a.output / "ledger.json").write_text(json.dumps(
        {"schema": 1, "changes": changes}, indent=2) + "\n")
    print(f"Updated {len(changes)} files across {len(directories)} reference directories")


if __name__ == "__main__":
    main()
