"""Cache both invariant N48 secret/address and public/address leaf prefixes."""
import json
from next_pair import H, R, run, save, sha

source = H / "alpha384f-draft/alpha384f_batch.c"
proof = json.loads((source.parent / "draft-model-verification.json").read_text())
assert proof["status"] == "PASS" and proof["source_sha256"] == sha(source)
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation/CEDRUSALPHA-384f"
text = source.read_text()
signatures = [
    ("const uint32_t addr[4][8], const unsigned char *secret)",
     "const uint32_t addr[4][8], const unsigned char *secret, const uint32_t prefix[8])"),
    ("const unsigned char *pub_seed)\n{",
     "const unsigned char *pub_seed, const uint32_t prefix[8])\n{"),
]
for before, after in signatures:
    assert text.count(before) == 1
    text = text.replace(before, after)
for function, loop in (("prf80x4", "    for (unsigned lane=0;lane<4;++lane) {"),
                       ("xof128x4", "    for (unsigned lane = 0; lane < 4; ++lane) {")):
    begin = text.index(loop, text.index("static void " + function))
    end = text.index("    pqf_sm3_compress4(state,words);" if function == "prf80x4" else
                     "    pqf_sm3_compress4(state, words);", begin)
    end = text.index("\n", end) + 1
    original = text[begin:end]
    text = text[:begin] + """    if (prefix) {
        for (unsigned w=0;w<8;++w)
            for (unsigned lane=0;lane<4;++lane)
                state[w][lane]=prefix[w];
    } else {
""" + original + "    }\n" + text[end:]
text = text.replace("void alpha384f_prf_batch(", "static void prf_prepared(")
text = text.replace("void alpha384f_thash_batch(", "static void thash_prepared(")
for signature in ("unsigned count)\n{",):
    assert text.count(signature) == 2
    text = text.replace(signature, "unsigned count, const uint32_t prefix[8])\n{")
text = text.replace("prf80x4(result,addr,secret);", "prf80x4(result,addr,secret,prefix);")
text = text.replace("xof128x4(result,addr,in,pub_seed);", "xof128x4(result,addr,in,pub_seed,prefix);")
public = r'''
void alpha384f_prf_batch(unsigned char out[4][SPX_N],
                        const unsigned char *secret, const uint32_t addr[4][8],
                        unsigned count)
{
    prf_prepared(out,secret,addr,count,NULL);
}

void alpha384f_thash_batch(unsigned char out[4][SPX_N],
                          const unsigned char in[4][SPX_N],
                          const unsigned char *pub_seed, const uint32_t addr[4][8],
                          unsigned count)
{
    thash_prepared(out,in,pub_seed,addr,count,NULL);
}

/* The first 16 address bytes contain only invariant layer/tree data.
 * Public batch entry points still accept different prefixes for each lane. */
_Static_assert(SPX_OFFSET_TYPE >= 16 && SPX_OFFSET_KP_ADDR1 >= 16 &&
               SPX_OFFSET_KP_ADDR2 >= 16 && SPX_OFFSET_CHAIN_ADDR >= 16 &&
               SPX_OFFSET_HASH_ADDR >= 16, "Invariant leaf prefix");
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
static void leaf_prefix(uint32_t prefix[8], const unsigned char *seed,
                         const uint32_t addr[8])
{
    unsigned char block[64];
    memcpy(block,seed,48);
    memcpy(block+48,addr,16);
    memcpy(prefix,sm3_iv,sizeof(sm3_iv));
    pqf_sm3_compress(prefix,block,1);
}

'''
text = text.replace("static void leaf_core", public + "static void leaf_core")
needle = "    set_keypair_addr(info->pk_addr, leaf_idx);\n"
assert text.count(needle) == 1
text = text.replace(needle, needle + """    uint32_t secret_prefix[8], public_prefix[8];
    leaf_prefix(secret_prefix,sk_seed,info->leaf_addr);
    leaf_prefix(public_prefix,pub_seed,info->leaf_addr);
""")
text = text.replace("alpha384f_prf_batch(value, sk_seed, addr, count);",
                    "prf_prepared(value, sk_seed, addr, count, secret_prefix);")
text = text.replace("alpha384f_thash_batch(value, value, pub_seed, addr, count);",
                    "thash_prepared(value, value, pub_seed, addr, count, public_prefix);")
text = text.replace("alpha384f_thash_batch(live_value, live_value, pub_seed, live_addr, active);",
                    "thash_prepared(live_value, live_value, pub_seed, live_addr, active, public_prefix);")
dest = H / "alpha384f-prefix-draft"
dest.mkdir()
(dest / "alpha384f_batch.c").write_text(text)
(dest / "alpha384f_batch.h").write_bytes(source.with_suffix(".h").read_bytes())
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / "alpha384f_batch.c",
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / "alpha384f_batch.c"),
    offset_header_sha256=sha(headers / "sm3_offsets.h"),
    descriptor_unchanged=True, shared_assembly_unchanged=True,
    changed_scope="Cache the secret48/address16 and pub48/address16 SM3 states once per leaf.",
    prerequisite="Original r42 main workspace PASS and prior raw preservation; matching original source; guarded draft proof; full API/KAT, timing, parent/main gates."))
print("ALPHA384F PREFIX DRAFT COMPILED", flush=True)
