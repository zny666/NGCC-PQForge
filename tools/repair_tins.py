#!/usr/bin/env python3
"""Repair Tins reference verification and enforce signature-buffer bounds."""
import argparse
import hashlib
import json
from pathlib import Path
import re

from repair_sqi_cleanup import replace_once, transform_function


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        p.error("use a fresh repair receipt directory")
    root = a.source.resolve()
    directories = sorted((root / "sign-29/Implementations/Reference_Implementation").glob("Tins*"))
    if len(directories) != 3:
        p.error("expected three Tins reference instances")
    pending, changes = [], []

    def edit(path, text, reason):
        before, after = path.read_bytes(), text.encode()
        if before == after:
            raise ValueError(f"unchanged repair: {path}")
        relative = path.relative_to(root)
        pending.append((path, a.output / "before" / relative, before, after))
        changes.append({"path": str(relative), "reason": reason,
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})

    for directory in directories:
        level = directory.name.removeprefix("Tins")
        path = directory / f"SIG_TINS{level}.c"
        text = path.read_bytes().decode()
        text = replace_once(text, '#include <stdio.h>', '#include <stdio.h>\n#include <stdint.h>')

        def keygen(body):
            return ("\n    if (!pk || !sk || !pk_len_bytes || !sk_len_bytes) return -2;\n" + body)

        def sign(body):
            body = ("\n    if (!sk || !sn || !sn_len_bytes || sk_len_bytes != SK_SIZE ||\n"
                    "        (m_len_bytes && !msg) ||\n"
                    "        m_len_bytes > SIZE_MAX / 8 - (1 + PK_SEEDLEN + SALT_SIZE +\n"
                    "            sizeof(hash_t) + (K * 2 * TAU + K + 7) / 8)) return -2;\n" + body)
            body = replace_once(body, "int NBytes =", "size_t NBytes =")
            body = replace_once(body, "int off =", "size_t off =")
            marker = "unsigned char *nonce = (unsigned char *)calloc(NBytes, sizeof(unsigned char));"
            body = replace_once(body, marker, marker + "\n    if (!nonce) { free(tree); free(comms); return -3; }")
            # A failing internal tree opener must never serialize beyond capacity.
            marker = "OpenRandomEva(tree, comms, h_piop, &ctr, path, &path_size, proof);"
            body = replace_once(body, marker, marker +
                                "\n    if (path_size < 0 || path_size > T_OPEN) {\n"
                                "        free(tree); free(comms); return -3;\n    }")
            return body

        def verify(body):
            prefix = ("\n    if (!pk || !sn || pk_len_bytes != PK_SIZE || (m_len_bytes && !m) ||\n"
                      "        m_len_bytes > SIZE_MAX / 8 - (1 + PK_SEEDLEN + SALT_SIZE +\n"
                      "            sizeof(hash_t) + (K * 2 * TAU + K + 7) / 8)) return -2;\n"
                      "    if ((K & 7) && (pk[PK_SIZE - 1] & ((1u << (8 - (K & 7))) - 1u))) return -2;\n")
            body = prefix + body
            marker = "path_size = (sn_len_bytes - NTemp) / NODE_SIZE;"
            body = replace_once(body, marker,
                "if (sn_len_bytes < (unsigned long long)NTemp || sn_len_bytes > SIG_SIZE ||\n"
                "        (sn_len_bytes - NTemp) % NODE_SIZE != 0 ||\n"
                "        (sn_len_bytes - NTemp) / NODE_SIZE > T_OPEN) return -2;\n"
                "    " + marker)
            body = replace_once(body, "int NBytes =", "size_t NBytes =")
            body = replace_once(body, "int off =", "size_t off =")
            marker = "unsigned char *nonce = (unsigned char *)calloc(NBytes, sizeof(unsigned char));"
            body = replace_once(body, marker, marker + "\n    if (!nonce) return -3;")
            if level == "128":
                # Hash the reconstructed transcript into the comparison buffer.
                call = "sm3hash(256, nonce, (1 + PK_SEEDLEN + SALT_SIZE + m_len_bytes + sizeof(hash_t))*8+K*2*TAU+K, h_piop);"
                body = replace_once(body, call, call.replace("h_piop);", "test_h_piop);"))
            if level == "512":
                # Recreate the packed auxiliary tail from the signature; the
                # original call wrote into the signature and read uninitialized scratch.
                call = "memcpy(sn+pos, stmp, (TAU*2*(N_TUPLE-2)+7)/8-1);"
                body = replace_once(body, call, "memcpy(stmp, sn+pos, (TAU*2*(N_TUPLE-2)+7)/8-1);")
            return body

        text = transform_function(text, "sig_keygen", keygen)
        text = transform_function(text, "sig_sign", sign)
        text = transform_function(text, "sig_verify", verify)
        edit(path, text, "Correct verification transcript buffers and enforce API lengths, allocation checks and bounded message arithmetic")

        path = directory / "bavc_commit.c"
        text = path.read_bytes().decode()
        text = replace_once(text, "for (int i = 0; i * 2 < TAU; i++)",
                            "for (int i = 0; i < TAU / 2; i++)")
        # Derive the exact number of seed nodes from the already-derived
        # challenge. The encoded path must have that many nodes before bavc_rec.
        helper = """
static int tins_path_node_count(const int challenge_points[TAU])
{
    unsigned char *revealed = calloc(2 * N_LEAVES - 1, 1);
    if (!revealed) return -1;
    memset(revealed + N_LEAVES - 1, 1, N_LEAVES);
    for (int e = 0; e < TAU; ++e) {
        if (challenge_points[e] < 0 || challenge_points[e] >= N) {
            free(revealed); return -1;
        }
        revealed[N_LEAVES - 1 + challenge_points[e] * TAU + e] = 0;
    }
    for (int i = N_LEAVES - 2; i >= 0; --i) {
        if (revealed[2 * i + 1] && revealed[2 * i + 2]) {
            revealed[i] = 1;
            revealed[2 * i + 1] = revealed[2 * i + 2] = 0;
        }
    }
    int count = 0;
    for (int i = 0; i < 2 * N_LEAVES - 1; ++i) count += revealed[i];
    free(revealed);
    return count;
}

"""
        pos = text.index("int ComputeEva(")
        text = text[:pos] + helper + text[pos:]

        def compute(body):
            marker = "ExpandChallengePoint(challenge_points, v_grinding, h_piop, ctr);"
            return replace_once(body, marker, marker +
                "\n    if (ctr < 0 || path_size < 0 || path_size > T_OPEN ||\n"
                "        tins_path_node_count(challenge_points) != path_size) return -1;")

        text = transform_function(text, "ComputeEva", compute)
        if level == "512":
            text = replace_once(text, "if (total_revealed > T_OPEN)\n    {\n        return -1;\n    }",
                                "if (total_revealed > T_OPEN)\n    {\n        free(revealed);\n        return -1;\n    }")
        edit(path, text, "Bound odd challenge-pair decoding and require exact encoded tree path size")

    for path, backup, before, after in pending:
        backup.parent.mkdir(parents=True, exist_ok=True)
        backup.write_bytes(before)
        path.write_bytes(after)
    (a.output / "ledger.json").write_text(json.dumps({"changes": changes,
        "validation": "pending", "signature_encoding": "original byte and nibble layout retained"}, indent=2) + "\n")
    print(f"Applied {len(changes)} Tins reference repairs; validation pending", flush=True)


if __name__ == "__main__":
    main()
