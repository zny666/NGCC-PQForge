"""Adapt the fixed SM3 scheduler to exact s-profile chain dimensions."""
import json
import re
from next_pair import H,R,sha,save,run

for variant,n,chains in (("160s",20,26),("256s",32,42)):
    source=(H/"cedrus160-draft/cedrusc_batch.c" if n==20
            else R/"vendor/ngcc-opt-aarch64/sign-03/private/256f/cedrusc_batch.c")
    headers=R/"vendor/ngcc/sign-03/Implementations/Reference_Implementation"/f"CEDRUSC-{variant}"
    params=headers/"params"/f"params-cedrusc-sm3-{variant}.h"
    text=params.read_text()
    w=re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",text)
    limits=[int(v.strip()) for v in w[1].split(",")]
    expected=([32,32]+[64]*24) if n==20 else ([32]+[64]*41)
    assert limits==expected and len(limits)==chains
    assert re.search(r"#define SPX_MAX_WOTS_W\s+64\b",text)
    kernel=source.read_text()
    old_chains=40 if n==20 else 64
    old=f"SPX_WOTS_LEN == {old_chains} && SPX_MAX_WOTS_W == 16"
    assert kernel.count(old)==1
    kernel=kernel.replace(old,f"SPX_WOTS_LEN == {chains} && SPX_MAX_WOTS_W == 64")
    kernel=kernel.replace('"CEDRUSC-160f shape"',f'"CEDRUSC-{variant} shape"')
    kernel=kernel.replace('"CEDRUSC-256 shape"',f'"CEDRUSC-{variant} shape"')
    dest=H/f"cedrus{variant}-draft"
    dest.mkdir()
    (dest/"cedrusc_batch.c").write_text(kernel)
    (dest/"cedrusc_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
    run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
        "-I"+str(headers),"-I"+str(dest),"-c",dest/"cedrusc_batch.c","-o",dest/"kernel.o"])
    save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
        source=str(source),source_sha256=sha(source),parameter_header=str(params),
        parameter_header_sha256=sha(params),N=n,chains=chains,chain_lengths=limits,
        kernel_sha256=sha(dest/"cedrusc_batch.c"),
        changed_scope="Selected s-profile dimensions only; fixed ordinary SM3 and accepted four-lane scheduler retained.",
        prerequisite="Freeze current descriptor after r29 publication. Independently model nonuniform s-chain lengths and two-lane tail; full API, generated KAT, parent and main rebuilds before promotion."))
    print("S PROFILE DRAFT COMPILED",variant,flush=True)
