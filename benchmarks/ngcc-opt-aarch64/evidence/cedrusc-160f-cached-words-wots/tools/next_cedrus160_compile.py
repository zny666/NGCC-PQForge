"""Compile the draft against the actual 160f headers and fixed dimensions."""
from next_pair import H,R,run,save,sha
lane=H/"cedrus160-draft"
headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation/CEDRUSC-160f"
run(lane,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(lane),"-c",lane/"cedrusc_batch.c","-o",lane/"kernel.o"])
save(lane/"shape-check.json",dict(status="PASS",scope="C compilation and N=20/40-chain/MAX_W16 static dimensions only",
    source_sha256=sha(lane/"cedrusc_batch.c"),mathematical_verification_pending=True))
