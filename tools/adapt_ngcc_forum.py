#!/usr/bin/env python3
"""Overlay pinned author reference releases and apply documented local repairs."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess

from audit_ngcc_snapshot_coverage import audit
from restore_ngcc_snapshot_profiles import prepare


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--authors", type=Path, required=True)
    p.add_argument("--author-archives", nargs="+", type=Path,
                   help="Independently downloaded pinned ZIPs or author repositories")
    p.add_argument("--ledger", type=Path, required=True)
    a = p.parse_args()
    root, authors = a.source.resolve(), a.authors.resolve()
    marker = root / "sign-25/Implementations/Reference_Implementation/SQISign2Dsquare-Level1-eff/hd.h"
    if "int theta_chain_comput_strategy(" in marker.read_text():
        p.error("use a fresh isolated harness checkout; this source already has the local repair")
    catalog = json.loads((authors / "provenance/source-catalog.json").read_text())
    changes, releases = [], []

    def write(path, data, reason, origin):
        before = path.read_bytes() if path.exists() else b""
        if before == data:
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        changes.append({"path": str(path.relative_to(root)), "reason": reason,
                        "origin": origin, "before_sha256": digest(before),
                        "after_sha256": digest(data)})

    def modify(path, transform, reason, origin):
        text = path.read_text()
        after = transform(text)
        write(path, after.encode(), reason, origin)

    for row in catalog:
        identity = row["id"]
        if row["source_kind"] != "latest-author-revision" or row.get("withdrawn"):
            continue
        matched, unmatched, target_only = [], [], []
        for ref in (authors / identity).rglob("Reference_Implementation"):
            target = root / ref.relative_to(authors)
            author_directories = {d.name for d in ref.iterdir() if d.is_dir()}
            if target.is_dir():
                target_only.extend(str(d.relative_to(root)) for d in target.iterdir()
                                   if d.is_dir() and d.name not in author_directories)
            for directory in ref.iterdir():
                if not directory.is_dir():
                    continue
                dest = target / directory.name
                if not dest.is_dir():
                    unmatched.append(str(directory.relative_to(authors)))
                    continue
                matched.append(str(directory.relative_to(authors)))
                for src in directory.rglob("*"):
                    if src.is_file() and not src.is_symlink():
                        write(dest / src.relative_to(directory), src.read_bytes(),
                              "Pinned author reference release", row["source_url"])
        releases.append({"id": identity, "source_url": row["source_url"],
                         "matched_reference_directories": matched,
                         "unmatched_reference_directories": unmatched,
                         "target_only_reference_directories": sorted(target_only)})

    archive_coverage = None
    if a.author_archives:
        archive_coverage = audit(root, authors, catalog, a.author_archives)
        verified = [row for row in archive_coverage["findings"]
                    if row["archive_status"] in ("pin_verified", "commit_verified")]
        # Check all archive paths and source pins before applying this overlay.
        for path, row in prepare(root, verified).items():
            write(path, row["data"], "Restore directory omitted from author snapshot",
                  row["source_url"])

    inventory = json.loads((Path(__file__).resolve().parents[1] /
                            "metadata/ngcc/candidates.json").read_text())
    sqi_origin = next(r["official_forum"] for r in inventory["candidates"] if r["id"] == "sign-25")
    for d in (root / "sign-25/Implementations/Reference_Implementation").glob("SQISign2Dsquare-*"):
        def api_lengths(s):
            s = s.replace("(void)sk_len_bytes;",
                "if (!sk || !sn || !sn_len_bytes || sk_len_bytes != SECRETKEY_BYTES || (!m && m_len_bytes)) return -2;")
            s = s.replace("(void)pk_len_bytes;\n\t(void)sn_len_bytes;",
                "if (!pk || !sn || pk_len_bytes != PUBLICKEY_BYTES || sn_len_bytes != SIGNATURE_BYTES || (!m && m_len_bytes)) return -2;")
            return s
        modify(d / "sqisign/SIG_AlgorithmInstance.c", api_lengths,
               "Check exact key/signature lengths before decoding", sqi_origin)
        def sampler(s):
            s = s.replace("mp_limb_t mask = ((mp_limb_t)-1) >> (sizeof_limb_bits - (len_bits % sizeof_limb_bits));",
                          "size_t top_bits = len_bits % sizeof_limb_bits;\n"
                          "    mp_limb_t mask = top_bits ? ((mp_limb_t)-1) >> "
                          "(sizeof_limb_bits - top_bits) : (mp_limb_t)-1;")
            s = s.replace("mp_limb_t *r = (mp_limb_t *)malloc(sizeof(mp_limb_t)*len_limbs);",
                          "mp_limb_t *r = (mp_limb_t *)calloc(len_limbs, sizeof(mp_limb_t));\n"
                          "    if (!r) { mpz_clear(bmina); return 0; }")
            return s.replace("err:\n    mpz_clear(bmina);",
                             "err:\n    free(r); /* tmp borrows r through mpz_roinit_n. */\n    mpz_clear(bmina);")
        modify(d / "intbig.c", sampler, "Fix full-limb shift UB and sampler limb leak", sqi_origin)
        modify(d / "fp2.c", lambda s: s.replace(
            "    fp2_t *t1=(fp2_t*)malloc(sizeof(fp2_t)*len);",
            "    if (len <= 0) return;\n    fp2_t *t1=(fp2_t*)malloc(sizeof(fp2_t)*len);").replace(
            "    fp2_t inverse;", "    if (!t1 || !t2) { free(t1); free(t2); abort(); }\n    fp2_t inverse;").replace(
            "fp2_mul(&x[i], &t1[i - 1], &t2[len - i - 1]);\n    }\n}",
            "fp2_mul(&x[i], &t1[i - 1], &t2[len - i - 1]);\n    }\n    free(t1);\n    free(t2);\n}"),
            "Release batched-inverse scratch buffers", sqi_origin)
        modify(d / "hd.h", lambda s: s.replace("void theta_chain_comput_strategy(",
                                              "int theta_chain_comput_strategy("),
               "Expose theta-chain failure status to verifier", sqi_origin)
        def chain(s):
            start = s.index("void\ntheta_chain_comput_strategy(")
            end = s.index("\n\nvoid\ntheta_chain_comput_strategy_faster_no_eval", start)
            body = s[start:end].replace("void\n", "int\n", 1)
            body = body.replace("out->steps = malloc((n - 1) * sizeof(theta_isogeny_t));",
                                "out->steps = NULL;\n"
                                "    if (n < 4) return 0;\n"
                                "    out->steps = calloc(n - 1, sizeof(theta_isogeny_t));\n"
                                "    if (!out->steps) return 0;")
            # Keep the original kernel-order requirement active in release builds.
            body = body.replace(
                "\tif (eight_above) {\n\t\tassert(test_point_order_twof(&bas2.P, &E12->E2, n + 2));",
                "\tif (!test_point_order_twof(&bas2.P, &E12->E2, n + 2 * eight_above)) {\n"
                "        free(out->steps); out->steps = NULL; return 0;\n    }\n"
                "\tif (eight_above) {\n\t\tassert(test_point_order_twof(&bas2.P, &E12->E2, n + 2));")
            body = body.replace("\ttodo[0] = n - adjusting;", "\tif (!todo) { free(out->steps); out->steps = NULL; return 0; }\n\ttodo[0] = n - adjusting;")
            marker = "\t// the first point"
            body = body.replace(marker,
                "\tint is_split = 0;\n"
                "    if (!points1 || !points2 || !Q1 || !Q2) goto cleanup;\n" + marker)
            body = body.replace("\tint is_split = splitting_comput", "\tis_split = splitting_comput")
            body = body.replace("\tassert(is_split);", "\tif (!is_split) goto cleanup;")
            body = body.replace(
                "\ttheta_product_structure_to_elliptic_product(&out->codomain, &out->last_step.B);\n}",
                "\ttheta_product_structure_to_elliptic_product(&out->codomain, &out->last_step.B);\n"
                "cleanup:\n    free(todo); free(points1); free(points2); free(Q1); free(Q2);\n"
                "    if (!is_split) { free(out->steps); out->steps = NULL; }\n"
                "    return is_split;\n}")
            return s[:start] + body + s[end:]
        modify(d / "theta_isogenies.c", chain,
               "Runtime kernel-order/split checks and chain scratch cleanup", sqi_origin)
        def verifier(s):
            start = s.index("int\nprotocols_verif_internal(")
            end = s.index("\nint protocols_sign(", start)
            body = s[start:end].replace("theta_chain_t isog;", "theta_chain_t isog = {0};")
            body = re.sub(
                r"theta_chain_comput_strategy\(&isog,(.*?)strategies\[0\],\s*0\);",
                r"if (!theta_chain_comput_strategy(&isog,\1strategies[0], 0)) {\n"
                r"#if COMPRESSED == 0\n    ibz_vec_2_finalize(&vec_chall);\n#endif\n    return 0;\n}",
                body, flags=re.S)
            body = body.replace("return verif;", "free(isog.steps);\n\treturn verif;")
            return s[:start] + body + s[end:]
        modify(d / "sqisign/sign.c", verifier,
               "Reject invalid theta chains before evaluation and release verifier chain", sqi_origin)

    zc_origin = "https://list.niccs.org.cn/archives/list/crypthashforum@list.niccs.org.cn/message/R4Y2U6SYSDUPFSVPGYIYSXGWVGQKVIDJ/"
    for path in (root / "hash-31").rglob("Reference_Implementation/*/CryptHash_AlgorithmInstance.c"):
        def domain(s):
            pattern = r"(ZuD(1280|1536)_plain_Initialize\(&st\);)"
            return re.sub(pattern, lambda m: m[1] + "\n"
                "    /* Revised team rule: final state bits 001 / 010 / 100. */\n"
                "    uint8_t domain_tag = digest_len_bits == 512 ? 0b001 :\n"
                "                         digest_len_bits == 768 ? 0b010 : 0b100;\n"
                f"    ZuD{m[2]}_plain_AddBytes(&st, &domain_tag, WIDTH_BYTES - 1, 1);", s)
        modify(path, domain, "Apply author three-bit cross-instance domain tag", zc_origin)
    a.ledger.parent.mkdir(parents=True, exist_ok=True)
    a.ledger.write_text(json.dumps({
        "schema": 1, "author_repository_commit": subprocess.check_output(
            ["git", "-C", str(authors), "rev-parse", "HEAD"], text=True).strip(),
        "releases": releases, "archive_coverage": archive_coverage,
        "changes": changes}, ensure_ascii=False, indent=2) + "\n")
    print(f"Applied {len(changes)} file changes from {len(releases)} author releases and local repairs")


if __name__ == "__main__":
    main()
