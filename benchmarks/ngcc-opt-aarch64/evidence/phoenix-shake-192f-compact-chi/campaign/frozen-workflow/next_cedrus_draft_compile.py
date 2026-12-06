"""Check draft C syntax and shape against both real 256-bit headers."""
from next_pair import H,R,run
lane=H/"cedrus256-draft"
for suffix in ("256f","256s"):
    reference=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation"/("CEDRUSC-"+suffix)
    run(lane,"compile-"+suffix,["clang","-O2","-std=gnu11","-fPIC",
        "-I"+str(reference),"-I"+str(lane),"-c",lane/"cedrusc_batch.c",
        "-o",lane/(suffix+".o")])
