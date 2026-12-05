import ctypes as C
import hashlib
import json
from pathlib import Path
import random

L = Path(__file__).resolve().parent
U = C.c_ulonglong
P = C.c_void_p


class Block(C.Structure):
    _fields_ = [("data", C.c_uint64 * 2)]


class Keys(C.Structure):
    _fields_ = [("keys", Block * 11), ("iv", Block)]


def bind(lib, name, args, result=C.c_int):
    fn = getattr(lib, name)
    fn.argtypes, fn.restype = args, result
    return fn


def load(side):
    lib = C.CDLL(str(L / side / "build/modules/sign-13/lib/libGreatWall128f.so"))
    bind(lib, "ngcc_seed", [P, U])
    bind(lib, "ngcc_random", [P, U])
    for name in ("pk", "sk", "sn"):
        bind(lib, f"sig_get_{name}_len_bytes", [], U)
    bind(lib, "sig_keygen", [P, C.POINTER(U), P, C.POINTER(U)])
    bind(lib, "sig_sign", [P, U, P, U, P, C.POINTER(U)])
    bind(lib, "sig_verify", [P, U, P, U, P, U])
    bind(lib, "aes_keygen", [C.POINTER(Keys), Block], None)
    bind(lib, "aes_encrypt_block_portable", [C.POINTER(Keys), Block, P], None)
    bind(lib, "aes_add_counter_to_iv_portable", [Block, C.c_uint32], Block)
    return lib


def oracle(libs):
    crypto = C.CDLL("/opt/homebrew/opt/openssl@3/lib/libcrypto.dylib")
    bind(crypto, "EVP_CIPHER_CTX_new", [], P)
    bind(crypto, "EVP_CIPHER_CTX_free", [P], None)
    bind(crypto, "EVP_aes_128_ecb", [], P)
    bind(crypto, "EVP_EncryptInit_ex", [P, P, P, P, P])
    bind(crypto, "EVP_CIPHER_CTX_set_padding", [P, C.c_int])
    bind(crypto, "EVP_EncryptUpdate", [P, P, C.POINTER(C.c_int), P, C.c_int])
    rng = random.Random(0x128F)
    cases = [(bytes(16), bytes(16)), (bytes([255])*16, bytes([255])*16),
             (bytes(range(16)), bytes.fromhex("00112233445566778899aabbccddeeff"))]
    cases += [(rng.randbytes(16), rng.randbytes(16)) for _ in range(1000)]
    for key, plain in cases:
        ctx = crypto.EVP_CIPHER_CTX_new()
        out = C.create_string_buffer(32)
        count = C.c_int()
        assert crypto.EVP_EncryptInit_ex(ctx, crypto.EVP_aes_128_ecb(), None, key, None) == 1
        assert crypto.EVP_CIPHER_CTX_set_padding(ctx, 0) == 1
        assert crypto.EVP_EncryptUpdate(ctx, out, C.byref(count), plain, 16) == 1
        assert count.value == 16
        expected = out.raw[:16]
        crypto.EVP_CIPHER_CTX_free(ctx)
        for lib in libs:
            keys = Keys()
            lib.aes_keygen(C.byref(keys), Block.from_buffer_copy(key))
            saved = bytes(keys)
            # Output offset varies across all 16 byte alignment positions.
            for offset in range(16):
                guard = C.create_string_buffer(b"\xa5"*64, 64)
                lib.aes_encrypt_block_portable(C.byref(keys), Block.from_buffer_copy(plain),
                                              C.byref(guard, 16 + offset))
                assert guard.raw[16+offset:32+offset] == expected
                assert guard.raw[:16+offset] == b"\xa5"*(16+offset)
                assert guard.raw[32+offset:] == b"\xa5"*(32-offset)
                assert bytes(keys) == saved
            alias = Block.from_buffer_copy(plain)
            lib.aes_encrypt_block_portable(C.byref(keys), alias, C.byref(alias))
            assert bytes(alias) == expected
    counters = (0, 1, 2, 255, 256, 65535, 65536, 0x7fffffff, 0xffffffff)
    ivs = [bytes(16), b"\xff"*16, b"\x00"*12+b"\xff"*4,
           bytes.fromhex("0123456789abcdeffedcba9876543210")]
    for iv in ivs:
        for ctr in counters:
            expected = ((int.from_bytes(iv, "big")+ctr) % (1 << 128)).to_bytes(16, "big")
            for lib in libs:
                assert bytes(lib.aes_add_counter_to_iv_portable(Block.from_buffer_copy(iv), ctr)) == expected
    return {"AES_OpenSSL_cases": len(cases), "guarded_alignment_outputs_per_side": len(cases)*16,
            "by_value_input_output_alias_cases_per_side": len(cases), "counter_cases_per_side": len(ivs)*len(counters),
            "oracle": "OpenSSL EVP AES-128-ECB; counters independent Python integer modulo 2^128",
            "limitation": "No pointer-overlap of restrict key schedule and output; that overlap is outside the contract."}


def api(libs):
    counts = [getattr(libs[0], f"sig_get_{n}_len_bytes")() for n in ("pk", "sk", "sn")]
    assert counts == [getattr(libs[1], f"sig_get_{n}_len_bytes")() for n in ("pk", "sk", "sn")]
    records, rejects, cross = [], 0, 0
    for index, mlen in enumerate((0, 1, 56, 65, 128, 257)):
        msg = bytes((j*13+index) % 256 for j in range(mlen))
        seed = bytes((j+17*index) % 256 for j in range(48))
        outputs = []
        for side, lib in zip(("installed", "candidate"), libs):
            pk, sk, sn = [C.create_string_buffer(n) for n in counts]
            a, b, c = U(), U(), U()
            assert lib.ngcc_seed(seed, len(seed)) == 0
            assert lib.sig_keygen(pk, C.byref(a), sk, C.byref(b)) == 0
            assert [a.value, b.value] == counts[:2]
            assert lib.sig_sign(sk, b.value, msg, mlen, sn, C.byref(c)) == 0
            assert c.value == counts[2]
            tail = C.create_string_buffer(64)
            assert lib.ngcc_random(tail, 512) == 0
            outputs.append((pk.raw, sk.raw, sn.raw, tail.raw))
            dest = L / "api-bytes" / side
            dest.mkdir(parents=True, exist_ok=True)
            for label, data in zip(("pk", "sk", "signature", "drng-tail"), outputs[-1]):
                (dest / f"{index}-{label}.bin").write_bytes(data)
        assert outputs[0] == outputs[1]
        for lib in libs:
            for pk, sk, sn, tail in outputs:
                assert lib.sig_verify(pk, len(pk), sn, len(sn), msg, mlen) == 0
                cross += 1
            pk, sk, sn, tail = outputs[0]
            bad = bytearray(sn)
            bad[len(sn)//2] ^= 1
            badpk = bytearray(pk)
            badpk[0] ^= 1
            malformed = [(pk, len(pk)-1, sn, len(sn), msg, mlen),
                         (pk, len(pk), sn, len(sn)-1, msg, mlen),
                         (pk, len(pk), sn+b"\0", len(sn)+1, msg, mlen),
                         (pk, len(pk), bytes(bad), len(sn), msg, mlen),
                         (bytes(badpk), len(pk), sn, len(sn), msg, mlen),
                         (None, len(pk), sn, len(sn), msg, mlen),
                         (pk, len(pk), None, len(sn), msg, mlen),
                         (pk, len(pk), sn, len(sn), None, 1),
                         (pk, len(pk), sn, len(sn), msg, 1 << 63)]
            if mlen:
                malformed.append((pk, len(pk), sn, len(sn), bytes([msg[0]^1])+msg[1:], mlen))
            for args in malformed:
                assert lib.sig_verify(*args) != 0
                rejects += 1
        records.append({"seed": seed.hex(), "message_bytes": mlen,
                        "sha256": [hashlib.sha256(x).hexdigest() for x in outputs[0]]})
    return {"exact_key_signature_and_DRNG_records": records, "cross_verifications": cross,
            "malformed_rejections_both_sides": rejects, "sizes": counts}


libs = [load(s) for s in ("installed", "candidate")]
result = {"oracle": oracle(libs), "api": api(libs), "pass": True}
(L / "correctness.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result))
