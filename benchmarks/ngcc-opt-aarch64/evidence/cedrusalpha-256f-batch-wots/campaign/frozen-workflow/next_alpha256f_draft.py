"""Adapt the N32 Alpha s draft to exact 63-chain fast-profile dimensions."""
import re
from next_pair import H,R,run,save,sha

source=H/"alpha256s-draft/alpha256s_batch.c"
header=source.with_suffix(".h")
text=source.read_text()
assert text.count("SPX_WOTS_LEN == 48 && SPX_MAX_WOTS_W == 46")==1
text=text.replace("SPX_WOTS_LEN == 48 && SPX_MAX_WOTS_W == 46",
                  "SPX_WOTS_LEN == 63 && SPX_MAX_WOTS_W == 18")
text=text.replace("Alpha256s","Alpha256f").replace("alpha256s_","alpha256f_")
dest=H/"alpha256f-draft"
dest.mkdir()
(dest/"alpha256f_batch.c").write_text(text)
(dest/"alpha256f_batch.h").write_text(header.read_text().replace(
    "alpha256s_","alpha256f_").replace("ALPHA256S_BATCH_H","ALPHA256F_BATCH_H"))
headers=R/"vendor/ngcc/sign-04/Implementations/Reference_Implementation/CEDRUSALPHA-256f"
params=headers/"params/params-cedrusa-sm3-256f.h"
lengths=[int(v.strip()) for v in re.search(r"#define SPX_WOTS_W_ARRAY \{([^}]+)\}",params.read_text())[1].split(",")]
assert lengths==[18]*63
run(dest,"shape-compile",["clang","-O2","-std=gnu11","-fPIC",
    "-I"+str(headers),"-I"+str(dest),"-c",dest/"alpha256f_batch.c","-o",dest/"kernel.o"])
save(dest/"draft-origin.json",dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source),source_sha256=sha(source),header_sha256=sha(header),
    kernel_sha256=sha(dest/"alpha256f_batch.c"),parameter_header_sha256=sha(params),
    N=32,chains=63,effective_chain_lengths=lengths[::-1],
    changed_scope="Exact 63-chain fast profile; fixed 64-byte PRF/96-byte thash unchanged from N32 draft, final three-chain tail uses scalar fallback.",
    validation_required="Integer full-leaf/PRF/thash model, aliases, guarded ABI, full API and KAT, three-way timing, independent parent and actual workspace builds."))
print("ALPHA256F DRAFT COMPILED",flush=True)
