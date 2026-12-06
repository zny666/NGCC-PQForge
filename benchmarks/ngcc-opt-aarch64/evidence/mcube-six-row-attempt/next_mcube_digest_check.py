"""Preflight new sponge model against all immutable reference parameters."""
from next_pair import H,budget,save,sha
from next_small_hash_trial import BASELINE
from next_mcube_digest import digest
from next_guarded_region import EndRegion
import ctypes as CT
import json
import random

def main():
    screen=H/"mcube-six-screen-01"
    record=json.loads((screen/"correctness.json").read_text())
    assert sha(H/"next_mcube_model.py")==record["model_sha256"]
    rng=random.Random(0x4d435542102);counts={}
    with budget.slot():
        for width,rate in ((512,960),(768,704),(1024,448)):
            module=BASELINE/"hash-17/lib"/f"libMasterCube-{width}.so"
            lib=CT.CDLL(str(module));fn=lib.CryptHash
            fn.argtypes=[CT.c_int,CT.c_void_p,CT.c_uint64,CT.c_void_p];fn.restype=CT.c_int
            checks=0
            lengths=sorted(set(range(17))|{n*rate+d for n in (1,2,3,4) for d in (-9,-8,-7,-1,0,1,7,8,9)}|{448,8191,8192,65536})
            for bits in lengths:
                message=rng.randbytes((bits+7)//8);expected=digest(message,bits,width)
                src,out=EndRegion(message),EndRegion(b"\xa5"*(width//8))
                try:
                    assert fn(width,src.pointer,bits,out.pointer)==0
                    assert out.bytes()==expected and src.bytes()==message,(width,bits)
                finally:src.close();out.close()
                checks+=1
            counts[str(width)]=dict(checks=checks,baseline_sha256=sha(module))
    save(screen/"digest-model-preflight.json",dict(status="PASS",parameters=counts,
        model_sha256=sha(H/"next_mcube_digest.py"),round_model_sha256=sha(H/"next_mcube_model.py")))
    print("MCUBE SPONGE MODEL PASS",counts,flush=True)

if __name__=="__main__":main()
