"""Prove existing fused PIKE field arithmetic at higher parameter levels."""
import ctypes as CT
import json
import random
import re
import sys
from next_pair import H, R, budget, run, save, sha
from next_cedrus_partial_model import EndPage

level = int(sys.argv[1])
assert len(sys.argv) == 2 and level in (2, 3)
source = R / "vendor/ngcc-opt-aarch64/kem-31/field_fused.c"
ref = R / "vendor/ngcc/kem-31/Implementations/Implementations/src"
bits = 765 if level == 2 else 1534
field = ref / f"gf/ref/NGCC_{level}/fp_p{bits}.c"
modarith = field.with_name(f"modarith_p{bits}.c")
header = ref / f"precomp/ref/NGCC_{level}/include/fp_constants.h"
n = int(re.search(r"#define NWORDS_FIELD (\d+)",header.read_text())[1])
width = int(re.search(r"#define FP_NBYTES (\d+)",header.read_text())[1])
radix = int(re.search(r"#define Radix (\d+)",modarith.read_text())[1])
limbs = [int(v,16) for v in re.findall(r"0x[0-9a-f]+",
    re.search(r"const uint64_t p\[NWORDS_FIELD\] = \{([^}]+)\}",field.read_text())[1])]
declared_modulus = sum(value << (radix*i) for i,value in enumerate(limbs))
p = int(re.search(r"python monty.py 64 (0x[0-9a-f]+)",modarith.read_text())[1],16)
# The exported reference p[] has a one-limb carry discrepancy; arithmetic
# uses the generated modarith routines. Keep that exported array unchanged,
# use the generator modulus, and independently check canonical arithmetic.
assert declared_modulus-p == 1 << radix
assert len(limbs) == n and p.bit_length() == bits and p % 4 == 3
dest = H / f"pike{level}-field-draft"
dest.mkdir()
# Use absolute submitted includes only for this standalone proof. The final
# candidate will reuse the installed relative-include file byte for byte.
text = source.read_text()
old = "../../ngcc/kem-31/Implementations/Implementations/src/"
assert text.count(old) == 4
(dest / "standalone_field.c").write_text(text.replace(old,str(ref)+"/"))
includes = [ref / "common/generic/include", ref / "gf/ref/include",
            header.parent, field.parent]
flags = ["clang","-O2","-std=gnu11","-dynamiclib","-DRADIX_64",
         f"-DNGCC_PIKE_LEVEL={level}",*("-I"+str(path) for path in includes)]
run(dest,"reference-link",[*flags,field,ref / "gf/ref/gfx/fp2.c",
    "-o",dest / "reference.dylib"])
run(dest,"fused-link",[*flags,dest / "standalone_field.c",
    "-o",dest / "fused.dylib"])
with budget.slot():
    libs = [CT.CDLL(str(dest / (side+".dylib"))) for side in ("reference","fused")]
    class Field2(CT.Structure):
        _fields_ = [("re",CT.c_uint64*n),("im",CT.c_uint64*n)]
    assert CT.sizeof(Field2) == 16*n and CT.alignment(Field2) == 8
    for lib in libs:
        for fn,count in (("fp_decode",2),("fp_encode",2),("fp2_add",3),
                         ("fp2_sub",3),("fp2_mul",3),("fp2_sqr",2),("fp2_inv",1)):
            getattr(lib,fn).argtypes,getattr(lib,fn).restype = [CT.c_void_p]*count,None
        lib.fp2_batched_inv.argtypes,lib.fp2_batched_inv.restype = [CT.c_void_p,CT.c_int],None
    def decode(lib,pair):
        obj = Field2()
        for fieldname,value in zip(("re","im"),pair):
            raw = CT.create_string_buffer(value.to_bytes(width,"little"))
            lib.fp_decode(getattr(obj,fieldname),raw)
        return obj
    def encode(lib,obj):
        result = []
        for fieldname in ("re","im"):
            raw = CT.create_string_buffer(width)
            lib.fp_encode(raw,getattr(obj,fieldname))
            result.append(int.from_bytes(raw.raw,"little"))
        return tuple(result)
    def mul(a,b):
        return ((a[0]*b[0]-a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def inv(a):
        norm = (a[0]*a[0]+a[1]*a[1])%p
        scale = pow(norm,p-2,p)
        return (a[0]*scale%p,-a[1]*scale%p)
    rng = random.Random(0xF1E10074+level)
    edges = [(0,0),(1,0),(0,1),(p-1,p-1),(p-1,1)]
    records = []
    for op in ("add","sub","mul","sqr","inv"):
        for case in range(40):
            a = edges[case] if case < len(edges) else (rng.randrange(p),rng.randrange(p))
            b = (rng.randrange(p),rng.randrange(p))
            expected = tuple((a[i]+b[i])%p for i in range(2)) if op=="add" else tuple(
                (a[i]-b[i])%p for i in range(2)) if op=="sub" else mul(a,b) if op=="mul" else mul(a,a) if op=="sqr" else inv(a)
            for alias in ("separate","left","right"):
                for lib in libs:
                    left,right,out = decode(lib,a),decode(lib,b),Field2()
                    left_before,right_before = bytes(left),bytes(right)
                    target = left if alias=="left" else right if alias=="right" else out
                    fn = getattr(lib,"fp2_"+op)
                    if op == "inv":
                        CT.memmove(CT.byref(target),CT.byref(left),CT.sizeof(left))
                        fn(CT.byref(target))
                    elif op == "sqr":
                        fn(CT.byref(target),CT.byref(left))
                    else:
                        fn(CT.byref(target),CT.byref(left),CT.byref(right))
                    assert encode(lib,target) == expected,(op,case,alias)
                    if target is not left: assert bytes(left)==left_before
                    if target is not right: assert bytes(right)==right_before
                records.append(dict(op=op,case=case,alias=alias))
    batches = []
    for count in (1,2,3,4,8,16,32,64):
        for zero_index in (-1,0,count//2,count-1):
            pairs = [(rng.randrange(1,p),rng.randrange(1,p)) for _ in range(count)]
            if zero_index >= 0: pairs[zero_index] = (0,0)
            expected = [inv(pair) for pair in pairs] if zero_index < 0 else [(0,0)]*count
            observed = []
            for lib in libs:
                array = (Field2*count)(*(decode(lib,pair) for pair in pairs))
                page = EndPage(bytes(array))
                try:
                    lib.fp2_batched_inv(page.pointer,count)
                    result = (Field2*count).from_buffer_copy(page.bytes())
                    actual = [encode(lib,item) for item in result]
                    assert actual == expected,(count,zero_index)
                    observed.append(actual)
                finally:
                    page.close()
            assert observed[0] == observed[1]
            batches.append(dict(count=count,zero_index=zero_index,guarded=True))
    save(dest / "field-model-verification.json",dict(status="PASS",level=level,
        full_api_acceptance_pending=True,field_bits=bits,limbs=n,radix=radix,
        scalar_alias_cases=len(records),guarded_batch_cases=len(batches),
        scalar_records=records,batch_records=batches,positive_batch_lengths_only=True,
        arithmetic_modulus=hex(p),declared_modulus=hex(declared_modulus),
        declared_modulus_difference=hex(declared_modulus-p),
        declared_reference_array_unchanged=True,
        source_sha256=sha(source),reference_field_sha256=sha(field),
        modulus_source_sha256=sha(modarith),parameter_header_sha256=sha(header),
        standalone_source_sha256=sha(dest/"standalone_field.c"),
        coordinator_sha256=sha(H/"next_pike_field_draft_model.py"),
        libraries={side:sha(dest/(side+".dylib")) for side in ("reference","fused")},
        scope="Canonical encodings against independent integer Fp2 model; reference parity, all scalar aliases, inaccessible-page batches and zero-factor semantics."))
    print("PIKE FUSED FIELD MODEL PASS",level,len(records),len(batches),flush=True)
