"""Deferred only: full raw-byte, DRNG-state and rejection parity.

Uses the signatures in Phoenix SIG_AlgorithmInstance.h and drng.h.
No timing, no subprocess, no build, no changes to source or vectors.
Run one parameter per process to isolate DSO globals.
"""
import argparse
import ctypes as C
import hashlib
import json
import mmap
from pathlib import Path

U = C.c_ulonglong
P = C.c_void_p


class DRNG(C.Structure):
    _fields_ = [("V", C.c_ubyte * 55), ("C", C.c_ubyte * 55),
                ("reseed_counter", C.c_ubyte * 55)]


class Guard:
    def __init__(self, n):
        self.n = n
        page = mmap.PAGESIZE
        body = max(page, ((n + 32 + page - 1) // page) * page)
        self.map = mmap.mmap(-1, body + 2 * page)
        self.anchor = (C.c_ubyte * (body + 2 * page)).from_buffer(self.map)
        self.base = C.addressof(self.anchor)
        libc = C.CDLL(None, use_errno=True)
        libc.mprotect.argtypes = [P, C.c_size_t, C.c_int]
        libc.mprotect.restype = C.c_int
        assert libc.mprotect(self.base, page, 0) == 0
        assert libc.mprotect(self.base + page + body, page, 0) == 0
        self.ptr = self.base + page + body - n
        C.memset(self.ptr - 32, 0xD3, 32)
        C.memset(self.ptr, 0xA5, n)

    def read(self):
        assert C.string_at(self.ptr - 32, 32) == b"\xd3" * 32
        return C.string_at(self.ptr, self.n)

    def put(self, value):
        assert len(value) <= self.n
        C.memmove(self.ptr, value, len(value))


def bind(path):
    lib = C.CDLL(str(path.resolve()), mode=C.RTLD_LOCAL)
    signatures = {
        "sig_get_pk_len_bytes": (U, []),
        "sig_get_sk_len_bytes": (U, []),
        "sig_get_sn_len_bytes": (U, []),
        "sig_keygen": (C.c_int, [P, C.POINTER(U), P, C.POINTER(U)]),
        "sig_sign": (C.c_int, [P, U, P, U, P, C.POINTER(U)]),
        "sig_verify": (C.c_int, [P, U, P, U, P, U]),
        "init_random_number": (C.c_int, [C.POINTER(DRNG), P, U]),
        "get_random_number": (C.c_int, [C.POINTER(DRNG), P, U]),
    }
    for name, (result, args) in signatures.items():
        fn = getattr(lib, name)
        fn.restype, fn.argtypes = result, args
    return lib, DRNG.in_dll(lib, "drng_algorithm")


def run(path, seed, message):
    lib, state = bind(path)
    pk_n, sk_n, sn_n = (getattr(lib, "sig_get_" + k + "_len_bytes")()
                       for k in ("pk", "sk", "sn"))
    assert 0 < pk_n < 1 << 20 and 0 < sk_n < 1 << 20
    assert 0 < sn_n < 1 << 24
    pk, sk, sn, msg = (Guard(n) for n in (pk_n, sk_n, sn_n, len(message)))
    msg.put(message)
    rows = []

    def snapshot(name, ret, lengths=()):
        rows.append((name, ret, tuple(lengths), pk.read(), sk.read(), sn.read(),
                     msg.read(), bytes(state)))

    assert C.sizeof(DRNG) == 165 and DRNG.reseed_counter.offset == 110
    seed_buffer = C.create_string_buffer(seed)
    init_ret = lib.init_random_number(C.byref(state), C.addressof(seed_buffer), len(seed))
    snapshot("init", init_ret)
    plen, slen, nlen = U(0xABCDEF), U(0xABCDEF), U(0xABCDEF)
    ret = lib.sig_keygen(pk.ptr, C.byref(plen), sk.ptr, C.byref(slen))
    snapshot("keygen", ret, (plen.value, slen.value))
    key_ok = ret == 0
    ret = lib.sig_sign(sk.ptr, sk_n, msg.ptr, len(message), sn.ptr, C.byref(nlen))
    snapshot("sign", ret, (nlen.value,))
    sign_ok = ret == 0
    valid_n = nlen.value if sign_ok else sn_n
    assert valid_n <= sn_n
    ret = lib.sig_verify(pk.ptr, pk_n, sn.ptr, valid_n, msg.ptr, len(message))
    snapshot("verify", ret)
    if sign_ok and key_ok:
        assert ret == 0
        original = sn.read()
        for pos in sorted({0, valid_n // 2, valid_n - 1}):
            changed = bytearray(original)
            changed[pos] ^= 1
            sn.put(bytes(changed))
            ret = lib.sig_verify(pk.ptr, pk_n, sn.ptr, valid_n, msg.ptr, len(message))
            snapshot("mutation-" + str(pos), ret)
        sn.put(original)
    for n in sorted({0, 1, max(0, valid_n - 1)}):
        ret = lib.sig_verify(pk.ptr, pk_n, sn.ptr, n, msg.ptr, len(message))
        snapshot("truncated-" + str(n), ret)
    # Short buffers end at a guard page, catching reads beyond stated length.
    short = Guard(max(1, valid_n - 1))
    short.put(sn.read()[:short.n])
    ret = lib.sig_verify(pk.ptr, pk_n, short.ptr, short.n, msg.ptr, len(message))
    snapshot("guarded-short", ret)
    for arg in range(4):
        args = [pk.ptr, C.byref(plen), sk.ptr, C.byref(slen)]
        args[arg] = None
        ret = lib.sig_keygen(*args)
        snapshot("null-keygen-" + str(arg), ret, (plen.value, slen.value))
    for arg in (0, 2, 4, 5):
        args = [sk.ptr, sk_n, msg.ptr, len(message), sn.ptr, C.byref(nlen)]
        args[arg] = None
        ret = lib.sig_sign(*args)
        snapshot("null-sign-" + str(arg), ret, (nlen.value,))
    for arg in (0, 2, 4):
        args = [pk.ptr, pk_n, sn.ptr, valid_n, msg.ptr, len(message)]
        args[arg] = None
        snapshot("null-verify-" + str(arg), lib.sig_verify(*args))
    snapshot("wrong-sk", lib.sig_sign(sk.ptr, sk_n - 1, msg.ptr, len(message),
                                     sn.ptr, C.byref(nlen)), (nlen.value,))
    snapshot("wrong-pk", lib.sig_verify(pk.ptr, pk_n - 1, sn.ptr, valid_n,
                                       msg.ptr, len(message)))
    # Consecutive generation checks that failures have identical DRNG effects.
    tail = Guard(256)
    ret = lib.get_random_number(C.byref(state), tail.ptr, 2048)
    snapshot("drng-tail", ret)
    rows.append(("tail-bytes", tail.read()))
    nlen.value = 0xABCDEF
    ret = lib.sig_sign(sk.ptr, sk_n, msg.ptr, len(message), sn.ptr, C.byref(nlen))
    snapshot("consecutive-sign", ret, (nlen.value,))
    return rows, key_ok, sign_ok


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--release-tests", action="store_true", required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = []
    # Seeds and bit-boundary message lengths are public deterministic fixtures.
    for case, n in enumerate((0, 1, 56, 73, 135, 136, 137, 272)):
        seed = bytes((i * 17 + case) & 255 for i in range(48))
        message = bytes((i * 29 + case) & 255 for i in range(n))
        baseline = run(args.baseline, seed, message)
        candidate = run(args.candidate, seed, message)
        assert baseline == candidate, ("protocol bytes/state/rejection mismatch", case)
        cases.append({"case": case, "message_bytes": n, "parity": True,
                      "baseline_keygen_success": baseline[1],
                      "baseline_sign_success": baseline[2]})
    receipt = {"status": "parity_pass", "performance_claim": None, "cases": cases,
               "baseline_sha256": hashlib.sha256(args.baseline.read_bytes()).hexdigest(),
               "candidate_sha256": hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
               "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    args.output.write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
