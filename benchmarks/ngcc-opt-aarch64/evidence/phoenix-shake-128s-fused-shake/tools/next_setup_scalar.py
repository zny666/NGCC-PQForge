"""Retain verified C rounds; remove buffering/decoding overhead separately."""
import re
import shutil
import sys
from next_pair import R,paths,sha,save
name=sys.argv[1]
identity,parameter,lane=paths(name)
assert name.startswith(("mofang","llh"))
lane.mkdir()
for side in ("installed","candidate"):
    root=lane/side/"project"; root.mkdir(parents=True)
    for folder in ("tools","src","include","cmake","tests","metadata"):
        shutil.copytree(R/folder,root/folder,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
    shutil.copy2(R/"CMakeLists.txt",root/"CMakeLists.txt")
    (root/"vendor").mkdir()
    (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc",target_is_directory=True)
    base=root/"vendor/ngcc-opt-aarch64"/identity
    base.parent.mkdir()
    shutil.copytree(R/"vendor/ngcc-opt-aarch64"/identity,base)
base=lane/"candidate/project/vendor/ngcc-opt-aarch64"/identity
if name.startswith("mofang"):
    source=base/(parameter+".c")
    text=source.read_text()
    old=re.search(r"static void MoFang_BC_1_DM\(.*?\n",text)[0]
    replacement="""static void MoFang_BC_1_DM(uint64_t state[3][3], uint64_t key[2][3][3])
{
    uint64_t s[3][3], k[2][3][3];
    memcpy(s, state, sizeof(s));
    memcpy(k, key, sizeof(k));
    encrypt1(s, k[0], k[1]);
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++)
            state[i][j] ^= s[i][j];
}
"""
    text=text.replace(old,replacement)
    changed=["MoFang_BC_1_DM"]
else:
    source=base/parameter/"llh_core.c"
    text=source.read_text()
    old=re.search(r"static void permutation\(State \*s\).*?\n",text)[0]
    text=text.replace(old,"""static void permutation(State *s)
{
    for (int r = 0; r < NR_DEFAULT; r++)
        llh_round(s->row, RC[r]);
}
""")
    pattern=r"void hash_absorb\(HashCtx \*ctx, const uint8_t \*data, size_t len\)\s*\{.*?\n\}"
    replacement="""void hash_absorb(HashCtx *ctx, const uint8_t *data, size_t len)
{
    if (ctx->buf_len != 0) {
        size_t take = RATE_BYTES - ctx->buf_len;
        if (take > len) take = len;
        if (take) memcpy(ctx->buf + ctx->buf_len, data, take);
        ctx->buf_len += take;
        if (take) data += take;
        len -= take;
        if (ctx->buf_len == RATE_BYTES) {
            hash_process_block(ctx, ctx->buf);
            ctx->buf_len = 0;
        }
    }
    while (len >= RATE_BYTES) {
        hash_process_block(ctx, data);
        data += RATE_BYTES;
        len -= RATE_BYTES;
    }
    if (len) {
        memcpy(ctx->buf + ctx->buf_len, data, len);
        ctx->buf_len += len;
    }
}"""
    text,count=re.subn(pattern,lambda m:replacement,text,flags=re.S)
    assert count==1
    changed=["permutation","hash_absorb"]
source.write_text(text)
prior=lane/"installed/project/vendor/ngcc-opt-aarch64"/identity
differences=[str(p.relative_to(base)) for p in base.rglob("*") if p.is_file() and
    p.read_bytes()!=(prior/p.relative_to(base)).read_bytes()]
assert differences==[str(source.relative_to(base))]
save(lane/"selection.json",{"schema":1,"candidates":[{"id":identity,"parameters":[parameter],"backends":["reference"]}]})
save(lane/"source-preservation.json",dict(status="PASS",changed_functions=changed,changed_files=differences,all_assembly_unchanged=True,
    other_parameter_sources_unchanged=True,source_sha256=sha(source)))
save(lane/"frozen-inputs.json",{"reference_receipt":sha(R/"vendor/ngcc/upstream.json"),"reference_root":str(R/"vendor/ngcc"),
    "sources":{str(p.relative_to(lane)):sha(p) for side in ("installed","candidate") for p in (lane/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
    "note":"MoFang retains scalar reference DM with existing safe rotate and LE message memcpy; LLH retains C rounds and absorbs complete blocks directly; API/padding unchanged."})
print("STAGED",name,str(lane),flush=True)
