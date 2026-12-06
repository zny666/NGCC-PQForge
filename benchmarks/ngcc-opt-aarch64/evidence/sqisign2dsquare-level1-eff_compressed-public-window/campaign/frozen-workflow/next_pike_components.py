"""Exercise the actual full PIKE modules against an integer Fp2 model and ABI."""
import ctypes as CT
import json
import random
import re
import sys
from next_pair import R, paths, libraries, save, sha
from next_guarded_region import EndRegion
from next_pike_support import check as support_check


def verify(name, side):
    assert name in ("pike2", "pike3")
    level = int(name[-1])
    identity, parameter, lane = paths(name)
    support_check(lane)
    target = libraries(name)[1] if side == "candidate" else (
        lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so")
    lib = CT.CDLL(str(target))
    ref = R / "vendor/ngcc/kem-31/Implementations/Implementations/src"
    bits = 765 if level == 2 else 1534
    modulus = ref / f"gf/ref/NGCC_{level}/modarith_p{bits}.c"
    header = ref / f"precomp/ref/NGCC_{level}/include/fp_constants.h"
    p = int(re.search(r"python monty.py 64 (0x[0-9a-f]+)", modulus.read_text())[1], 16)
    n = int(re.search(r"#define NWORDS_FIELD (\d+)", header.read_text())[1])
    width = int(re.search(r"#define FP_NBYTES (\d+)", header.read_text())[1])

    class Field2(CT.Structure):
        _fields_ = [("re", CT.c_uint64 * n), ("im", CT.c_uint64 * n)]

    for fn, count in (("fp_decode", 2), ("fp_encode", 2), ("fp2_add", 3),
                      ("fp2_sub", 3), ("fp2_mul", 3), ("fp2_sqr", 2), ("fp2_inv", 1)):
        getattr(lib, fn).argtypes, getattr(lib, fn).restype = [CT.c_void_p] * count, None
    lib.fp2_batched_inv.argtypes = [CT.c_void_p, CT.c_int]
    lib.fp2_batched_inv.restype = None

    def decode(pair):
        obj = Field2()
        for key, value in zip(("re", "im"), pair):
            raw = CT.create_string_buffer(value.to_bytes(width, "little"))
            lib.fp_decode(getattr(obj, key), raw)
        return obj

    def encode(obj):
        values = []
        for key in ("re", "im"):
            raw = CT.create_string_buffer(width)
            lib.fp_encode(raw, getattr(obj, key))
            values.append(int.from_bytes(raw.raw, "little"))
        return tuple(values)

    def mul(a, b):
        return ((a[0] * b[0] - a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)

    def inv(a):
        s = pow((a[0] * a[0] + a[1] * a[1]) % p, p - 2, p)
        return a[0] * s % p, -a[1] * s % p

    rng = random.Random(0xF1E1A074 + level)
    edges = [(0, 0), (1, 0), (0, 1), (p - 1, p - 1), (p - 1, 1)]
    scalar = []
    for op in ("add", "sub", "mul", "sqr", "inv"):
        for case in range(40):
            a = edges[case] if case < len(edges) else (rng.randrange(p), rng.randrange(p))
            b = rng.randrange(p), rng.randrange(p)
            expected = (tuple((a[i] + b[i]) % p for i in range(2)) if op == "add" else
                        tuple((a[i] - b[i]) % p for i in range(2)) if op == "sub" else
                        mul(a, b) if op == "mul" else mul(a, a) if op == "sqr" else inv(a))
            for alias in ("separate", "left", "right"):
                left, right, out = decode(a), decode(b), Field2()
                before_left, before_right = bytes(left), bytes(right)
                target_obj = left if alias == "left" else right if alias == "right" else out
                fn = getattr(lib, "fp2_" + op)
                if op == "inv":
                    CT.memmove(CT.byref(target_obj), CT.byref(left), CT.sizeof(left))
                    fn(CT.byref(target_obj))
                elif op == "sqr":
                    fn(CT.byref(target_obj), CT.byref(left))
                else:
                    fn(CT.byref(target_obj), CT.byref(left), CT.byref(right))
                assert encode(target_obj) == expected, (op, case, alias)
                if target_obj is not left:
                    assert bytes(left) == before_left
                if target_obj is not right:
                    assert bytes(right) == before_right
                scalar.append(dict(op=op, case=case, alias=alias))
    batches = []
    for count in (1, 2, 3, 4, 8, 16, 32, 64):
        for zero_index in (-1, 0, count // 2, count - 1):
            pairs = [(rng.randrange(1, p), rng.randrange(1, p)) for _ in range(count)]
            if zero_index >= 0:
                pairs[zero_index] = (0, 0)
            expected = [inv(a) for a in pairs] if zero_index < 0 else [(0, 0)] * count
            array = (Field2 * count)(*(decode(a) for a in pairs))
            page = EndRegion(bytes(array))
            try:
                lib.fp2_batched_inv(page.pointer, count)
                result = (Field2 * count).from_buffer_copy(page.bytes())
                assert [encode(a) for a in result] == expected, (count, zero_index)
            finally:
                page.close()
            batches.append(dict(count=count, zero_index=zero_index, guarded=True))
    abi = CT.CDLL(str(lane / "abi.dylib")).pqf_check_abi
    abi.argtypes, abi.restype = [CT.c_void_p] * 9, CT.c_int
    left, right, out = decode((7, 9)), decode((11, 13)), Field2()
    abi_records = []
    for op in ("add", "sub", "mul", "sqr", "inv"):
        if op == "inv":
            CT.memmove(CT.byref(out), CT.byref(left), CT.sizeof(out))
        args = ([CT.byref(out)] if op == "inv" else
                [CT.byref(out), CT.byref(left)] if op == "sqr" else
                [CT.byref(out), CT.byref(left), CT.byref(right)])
        assert abi(getattr(lib, "fp2_" + op), *args, *([None] * (8 - len(args)))) == 0
        abi_records.append(op)
    array = (Field2 * 4)(*(decode((i + 1, i + 2)) for i in range(4)))
    assert abi(lib.fp2_batched_inv, array, CT.c_void_p(4), *([None] * 6)) == 0
    abi_records.append("batched_inv")
    result = dict(status="PASS", integer_checks=len(scalar) + len(batches),
        scalar_alias_cases=len(scalar), guarded_batch_cases=len(batches),
        scalar_records=scalar, batch_records=batches, abi_entries=abi_records,
        arithmetic_modulus=hex(p), modulus_source_sha256=sha(modulus),
        parameter_header_sha256=sha(header), library=dict(path=str(target), sha256=sha(target)),
        scope="Actual full-module Fp2 outputs versus independent integer arithmetic; scalar aliases, inaccessible-page batches and zero-factor semantics; callee-saved GPR/SIMD, stack and platform register.")
    save(lane / ("component-" + side + ".json"), result)
    print(json.dumps(dict(name=name, side=side, status="PASS",
        integer_checks=result["integer_checks"], abi_entries=len(abi_records))), flush=True)


if __name__ == "__main__":
    assert len(sys.argv) == 3
    verify(*sys.argv[1:])
