"""Independent loaded-message basis and boundary checks on actual module."""
from next_pair import H, budget, save, sha
from next_guarded_region import EndRegion
import ctypes as CT
import random
import sys
from pathlib import Path
sys.path.insert(0,str(H.parent/"breadth-r05"))
from parent_wchain_oracle import compress


def main():
    library,destination=sys.argv[1:]
    rng=random.Random(0x57434892)
    cases=[([0]*9,bytes(144)),([(1<<64)-1]*9,bytes([255])*144)]
    cases += [([rng.getrandbits(64) for _ in range(9)],rng.randbytes(144)) for _ in range(32)]
    for bit in range(1728):
        state=[0]*9;block=bytearray(144)
        if bit<576: state[bit//64]=1<<(bit%64)
        else: block[(bit-576)//8]=1<<((bit-576)%8)
        cases.append((state,bytes(block)))
    checks=0
    with budget.slot():
        lib=CT.CDLL(library);fn=lib.pqf_wchain_v1_loaded
        fn.argtypes=[CT.c_void_p]*4;fn.restype=None
        for index,(st,block) in enumerate(cases):
            expected=b"".join(v.to_bytes(8,"little") for v in compress(st,block))
            state_bytes=b"".join(v.to_bytes(8,"little") for v in st)
            message=b"".join(int.from_bytes(block[i:i+8],"big").to_bytes(8,"little") for i in range(0,144,8))
            for alias in (False,True):
                state=EndRegion(state_bytes);a=EndRegion(message[:72]);b=EndRegion(message[72:])
                out=state if alias else EndRegion(b"\xa5"*72)
                try:
                    fn(out.pointer,state.pointer,a.pointer,b.pointer)
                    assert out.bytes()==expected,(index,alias)
                    assert a.bytes()==message[:72] and b.bytes()==message[72:]
                    if not alias: assert state.bytes()==state_bytes
                    checks+=1
                finally:
                    if not alias:out.close()
                    state.close();a.close();b.close()
    save(destination,dict(status="PASS",checks=checks,basis_bits=1728,
         library_sha256=sha(library),helper_sha256=sha(__file__),
         scope="Full compression integer oracle; loaded words, page-end bounds, read-only parity and state/output alias."))
    print("WCHAIN LOADED BASIS PASS",checks,flush=True)


if __name__=="__main__":main()
