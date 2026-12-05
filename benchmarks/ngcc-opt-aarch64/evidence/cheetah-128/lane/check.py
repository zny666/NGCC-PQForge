import ctypes as C
import hashlib
import json
from pathlib import Path
import random

L = Path(__file__).resolve().parent
U = C.c_ulonglong
B = C.c_ubyte
P = C.POINTER(B)
libs = [C.CDLL(str(L/s/"build/modules/kem-09/lib/libCheetah128.so"), mode=C.RTLD_LOCAL) for s in ("installed", "candidate")]
class DRNG(C.Structure):
    _fields_ = [(x, B*55) for x in ("V", "C", "reseed_counter")]

for lib in libs:
    lib.init_random_number.argtypes = [C.POINTER(DRNG), P, U]
    lib.get_random_number.argtypes = [C.POINTER(DRNG), P, U]
    lib.kem_keygen.argtypes = [P, C.POINTER(U), P, C.POINTER(U)]
    lib.kem_enc.argtypes = [P, U, P, C.POINTER(U), P, C.POINTER(U)]
    lib.kem_dec.argtypes = [P, U, P, U, P, C.POINTER(U)]
    lib.sample_noise_vector.argtypes = [P, C.POINTER(C.c_int16), C.c_size_t]

def buf(n):
    a = (B*(n+32))(*([0xA5]*(n+32)))
    return a, C.cast(C.byref(a, 16), P)

def checked(a, n):
    assert bytes(a[:16]) == bytes([0xA5]*16)
    assert bytes(a[n+16:]) == bytes([0xA5]*16)
    return bytes(a[16:n+16])

def array(b):
    return (B*len(b)).from_buffer_copy(b)

def seed(lib, data):
    ctx = DRNG.in_dll(lib, "drng_algorithm")
    assert lib.init_random_number(C.byref(ctx), array(data), len(data)) == 0

def next_bytes(lib):
    out = (B*64)()
    ctx = DRNG.in_dll(lib, "drng_algorithm")
    assert lib.get_random_number(C.byref(ctx), out, 512) == 0
    return bytes(out)

sizes = []
for lib in libs:
    sizes.append([int(getattr(lib, "kem_get_"+x+"_len_bytes")()) for x in ("pk", "sk", "ct", "ss")])
assert sizes[0] == sizes[1] == [832, 1936, 864, 16]
pk_n, sk_n, ct_n, ss_n = sizes[0]
records = []
(L/"api-bytes").mkdir(exist_ok=True)
for case in range(12):
    outputs = []
    seeds = bytes((i + case*17) & 255 for i in range(48))
    for side, lib in zip(("installed", "candidate"), libs):
        seed(lib, seeds)
        pk, pp = buf(pk_n); sk, sp = buf(sk_n)
        pn, sn = U(0), U(0)
        assert lib.kem_keygen(pp, C.byref(pn), sp, C.byref(sn)) == 0
        assert (pn.value, sn.value) == (pk_n, sk_n)
        ct, cp = buf(ct_n); ss, qp = buf(ss_n)
        cn, qn = U(0), U(0)
        assert lib.kem_enc(pp, pk_n, qp, C.byref(qn), cp, C.byref(cn)) == 0
        assert (cn.value, qn.value) == (ct_n, ss_n)
        out, op = buf(ss_n); on = U(0)
        before = bytes(DRNG.in_dll(lib, "drng_algorithm"))
        assert lib.kem_dec(sp, sk_n, cp, ct_n, op, C.byref(on)) == 0
        assert on.value == ss_n
        assert before == bytes(DRNG.in_dll(lib, "drng_algorithm"))
        vals = [checked(x, n) for x, n in ((pk,pk_n),(sk,sk_n),(ct,ct_n),(ss,ss_n),(out,ss_n))]
        assert vals[3] == vals[4]
        vals.append(next_bytes(lib))
        outputs.append(vals)
        for name, data in zip(("pk","sk","ct","ss","dec-ss","next-drng"), vals):
            (L/"api-bytes"/f"{case:02}-{side}-{name}.bin").write_bytes(data)
    assert outputs[0] == outputs[1]
    pkb, skb, ctb, secret = outputs[0][:4]
    mutations = [("valid", ctb), ("first-bit", bytes([ctb[0]^1])+ctb[1:]),
                 ("last-bit", ctb[:-1]+bytes([ctb[-1]^128])),
                 ("all-zero", bytes(ct_n)), ("all-ff", bytes([255]*ct_n))]
    rejection = []
    for name, ciphertext in mutations:
        results = []
        for side, lib in zip(("installed", "candidate"), libs):
            seed(lib, seeds)
            before = bytes(DRNG.in_dll(lib, "drng_algorithm"))
            out, op = buf(ss_n); on = U(999)
            rc = lib.kem_dec(array(skb), sk_n, array(ciphertext), ct_n, op, C.byref(on))
            data = checked(out, ss_n)
            assert before == bytes(DRNG.in_dll(lib, "drng_algorithm"))
            results.append((rc, on.value, data, next_bytes(lib)))
            (L/"api-bytes"/f"{case:02}-{side}-cross-{name}-ss.bin").write_bytes(data)
        assert results[0] == results[1]
        assert results[0][0:2] == (0, ss_n)
        if name == "valid":
            assert results[0][2] == secret
        else:
            assert results[0][2] != secret
        rejection.append({"case": name, "rc": results[0][0], "ss_length": results[0][1], "ss": results[0][2].hex()})
    records.append({"case": case, "seed": seeds.hex(), "implicit_rejection": rejection})

# Installed APIs ignore declared lengths: only use full physical backing buffers.
for lib in libs:
    for sk_len, ct_len in ((0,0),(sk_n-1,ct_n-1),(sk_n+1,ct_n+1)):
        out, op = buf(ss_n); on = U(0)
        assert lib.kem_dec(array(skb), sk_len, array(ctb), ct_len, op, C.byref(on)) == 0
        assert on.value == ss_n and checked(out, ss_n) == secret

# Independent bit-stream oracle, exhaustive 10-bit values and odd lengths.
rng = random.Random(12809)
arithmetic = 0
for n in (0,1,2,3,4,5,7,8,9,127,128,639,640,641):
    for repetition in range(8):
        data = bytes(rng.randrange(256) for _ in range((10*n+7)//8))
        expected = []
        for i in range(n):
            bits = [(data[(10*i+b)//8] >> ((10*i+b)%8)) & 1 for b in range(10)]
            expected.append(sum(bits[:5])-sum(bits[5:]))
        for lib in libs:
            for offset in (0,1,2,7,15):
                source = (B*(len(data)+offset+16))()
                C.memmove(C.byref(source, offset), data, len(data))
                target = (C.c_int16*(n+16))(*([12345]*(n+16)))
                lib.sample_noise_vector(C.cast(C.byref(source,offset),P), C.cast(C.byref(target, 16), C.POINTER(C.c_int16)), n)
                assert list(target[8:8+n]) == expected
                assert list(target[:8]) == list(target[n+8:]) == [12345]*8
                arithmetic += n
for value in range(1024):
    expected = sum((value>>b)&1 for b in range(5))-sum((value>>b)&1 for b in range(5,10))
    for lib in libs:
        source = array(value.to_bytes(2, "little"))
        out = C.c_int16()
        lib.sample_noise_vector(source, C.byref(out), 1)
        assert out.value == expected
        arithmetic += 1
# Exact and partial input/output overlap preserve the original sequential writes.
for n in (1,7,640):
    for delta in (0,2,4,16):
        data = bytes(rng.randrange(256) for _ in range(2*n+delta+32))
        results = []
        for lib in libs:
            source = array(data)
            lib.sample_noise_vector(source, C.cast(C.byref(source, delta), C.POINTER(C.c_int16)), n)
            results.append(bytes(source))
        assert results[0] == results[1]
json.dump({"status":"PASS", "direct_cases":12, "cross_decaps_and_malformed_cases":60,
           "sizes":sizes[0], "arithmetic_coefficients":arithmetic,
           "oracle":"independent ten-bit stream sums; exhaustive 1024 words",
           "alias_cases":12, "full_backing_wrong_declared_length_cases":6, "records":records,
           "semantics":"valid-length mutations return 0 and 16-byte altered secrets; installed non-Boolean byte-mask rejection retained; wrong declared lengths use full backing buffers; no NULL or physically truncated input"},
          (L/"correctness.json").open("w"), indent=2)
print("PASS exact pk/sk/ct/ss, cross-decaps, implicit rejection, DRNG, guards and arithmetic")
