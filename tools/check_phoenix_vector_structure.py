#!/usr/bin/env python3
"""Diagnose Phoenix author TFORS records without changing modules or vectors."""
import argparse
import ctypes as C
import hashlib
import json
from pathlib import Path

from check_ngcc_signature_vectors import records
from test_ngcc_forum import PTR, U8, array


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--vectors", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--native-counter-start", type=int, choices=(0, 1), default=1)
    p.add_argument("--include-wide", action="store_true",
                   help="Compare only the defined 32-byte PRF prefix for wide nodes")
    a = p.parse_args()
    results = []
    parameters = [
            ("128s", 16, 70, 10, 9, 14, 16), ("128f", 16, 68, 17, 7, 19, 32),
            ("192s", 24, 63, 9, 12, 19, 32), ("192f", 24, 68, 17, 8, 29, 32),
            ("256s", 32, 66, 11, 12, 24, 32), ("256f", 32, 64, 16, 8, 47, 64)]
    if a.include_wide:
        parameters += [("384s", 48, 66, 11, 12, 37, 64),
                       ("384f", 48, 68, 17, 11, 39, 64),
                       ("512s", 64, 64, 8, 12, 57, 64),
                       ("512f", 64, 68, 17, 11, 58, 64)]
    for level, n, height, layers, bits, k, kp in parameters:
        module = a.source / "sign-19/lib" / f"libPhoenix-SM3-{level}.so"
        vector = a.vectors / f"KAT_SIG_Phoenix-SM3-{level}.txt"
        before = hashlib.sha256(module.read_bytes()).hexdigest()
        lib = C.CDLL(str(module))
        lib.sm3.argtypes = [PTR, PTR, C.c_size_t]
        lib.SPX_initialize_hash_function.argtypes = [C.c_void_p]
        lib.SPX_prf_addr.argtypes = [PTR, C.c_void_p, C.c_void_p]
        lib.SPX_hash_message.argtypes = [PTR, C.POINTER(C.c_uint64),
                                       C.POINTER(C.c_uint32), PTR, PTR, PTR,
                                       C.c_ulonglong, C.c_void_p]
        for fn in (lib.SPX_initialize_hash_function, lib.SPX_prf_addr,
                   lib.SPX_hash_message, lib.sm3):
            fn.restype = None

        def sm3(data):
            out = (U8 * 32)()
            lib.sm3(out, array(data or b"\0"), len(data))
            return bytes(out)

        def expand(data, size, start):
            return b"".join(sm3(data + counter.to_bytes(4, "big"))
                            for counter in range(start, start + (size + 31) // 32))[:size]

        rows, tails, repeated_tails, randomization_pad_matches = [], [], 0, 0
        for record in records(vector):
            pk, sk, message, sig = [bytes.fromhex(record[name])
                                    for name in ("PK", "SK", "M", "Sn")]
            if len(pk) != 2 * n or len(sk) != 4 * n or len(sig) < n + 6 + k * n:
                raise ValueError(f"unexpected vector dimensions: {level} {record['Count']}")
            ctx = (C.c_uint64 * 512)()
            C.memmove(ctx, pk[:n] + sk[:n], 2 * n)
            lib.SPX_initialize_hash_function(ctx)
            counter = int.from_bytes(sig[n:n + 4], "big")
            encoded_length = int.from_bytes(sig[n + 4:n + 6], "big")
            signed_message = message + counter.to_bytes(4, "big")
            seed = sig[:n] + pk[:n] + sm3(sig[:n] + pk + signed_message)
            digest_bytes = (bits * k + 7) // 8 + n
            tree_bits, leaf_bits = (height // layers) * (layers - 1), height // layers
            tree_bytes, leaf_bytes = (tree_bits + 7) // 8, (leaf_bits + 7) // 8
            total = digest_bytes + tree_bytes + leaf_bytes
            native_digest = (U8 * digest_bytes)()
            native_tree, native_leaf = C.c_uint64(), C.c_uint32()
            lib.SPX_hash_message(native_digest, C.byref(native_tree), C.byref(native_leaf),
                                 array(sig[:n]), array(pk), array(signed_message),
                                 len(signed_message), ctx)
            variants = []
            for message_start in (0, 1):
                output = expand(seed, total, message_start)
                digest = output[:digest_bytes]
                tree = int.from_bytes(output[digest_bytes:digest_bytes + tree_bytes], "big")
                tree &= (1 << tree_bits) - 1
                leaf = int.from_bytes(output[-leaf_bytes:], "big") & ((1 << leaf_bits) - 1)
                if message_start == a.native_counter_start:
                    assert bytes(native_digest) == digest
                    assert native_tree.value == tree and native_leaf.value == leaf
                for indices_start in (0, 1):
                    rnd = expand(digest[:n] + pk[:n], 512, indices_start)
                    rejected = set()
                    for pos in range(0, len(rnd), 8):
                        rejected.add(int.from_bytes(rnd[pos:pos + 8], "big") & (kp - 1))
                        if len(rejected) == kp - k:
                            break
                    if len(rejected) != kp - k:
                        raise ValueError("insufficient deterministic index stream")
                    sets = [index for index in range(kp) if index not in rejected]
                    for offset in (0, n):
                        indices = sorted(sets[i] + kp * sum(
                            ((digest[offset + (i * bits + j) // 8] >>
                              ((i * bits + j) % 8)) & 1) << j for j in range(bits))
                                         for i in range(k))
                        current, count = indices, 0
                        for _ in range(bits + (kp.bit_length() - 1)):
                            count += sum((index ^ 1) not in current for index in current)
                            current = sorted({index // 2 for index in current})
                        matched = 0
                        for i, index in enumerate(indices):
                            address = bytearray(32)
                            address[1:9] = tree.to_bytes(8, "big")
                            address[9] = 6
                            address[10:14] = leaf.to_bytes(4, "big")
                            address[18:22] = index.to_bytes(4, "big")
                            expected = sig[n + 6 + i * n:n + 6 + (i + 1) * n]
                            if n <= 32:
                                out = (U8 * n)()
                                lib.SPX_prf_addr(out, ctx, array(address))
                                matched += bytes(out) == expected
                            else:
                                # Never call the wide PRF's out-of-bounds copy.
                                prefix = sm3(pk[:n] + bytes(64 - n) + address + sk[:n])
                                matched += prefix == expected[:32]
                        variants.append({"message_expansion_counter_start": message_start,
                                         "indices_expansion_counter_start": indices_start,
                                         "leaf_bits_byte_offset": offset,
                                         "computed_tfors_length": (k + count) * n,
                                         "encoded_length_matches": (k + count) * n == encoded_length,
                                         "bytes_compared_per_leaf": min(n, 32),
                                         "secret_leaves_compared": k, "secret_leaves_matching": matched})
            if n > 32:
                for i in range(k):
                    value = sig[n + 6 + i * n:n + 6 + (i + 1) * n]
                    tails.append(value[32:])
                    repeated_tails += value[32:] == value[:n - 32]
                randomization_pad_matches += sig[32:n] == bytes(
                    value ^ 0x5c for value in sk[n + 32:2 * n])
            rows.append({"count": record["Count"], "encoded_tfors_length": encoded_length,
                         "variants": variants})
        assert hashlib.sha256(module.read_bytes()).hexdigest() == before
        results.append({"instance": f"Phoenix-SM3-{level}", "module_sha256": before,
                        "vector_sha256": hashlib.sha256(vector.read_bytes()).hexdigest(),
                        "records": rows, "full_prf_output_compared": n <= 32,
                        "wide_tail_statistics": {
                            "tails": len(tails), "distinct_tails": len(set(tails)),
                            "zero_tails": sum(not any(tail) for tail in tails),
                            "tails_repeating_digest_prefix": repeated_tails,
                            "randomization_tails_matching_secret_outer_pad_records":
                                randomization_pad_matches}})
        print(f"Phoenix-SM3-{level}: {len(rows)} records; matching "
              f"{'full leaf sets' if n <= 32 else '32-byte leaf-prefix sets'}="
              f"{sum(v['secret_leaves_matching'] == k for r in rows for v in r['variants'])}",
              flush=True)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps({"scope": "Diagnostic comparisons of MGF1 and ICCS pseudoXOF "
                                            "counter conventions and TFORS bit offsets; "
                                            "no construction or vector changes",
                                  "results": results}, indent=2) + "\n")


if __name__ == "__main__":
    main()
