"""Draft vector staging for Alpha s-profile partial groups of two or three."""
import sys
from next_pair import H, R, run, sha, save

name = sys.argv[1]
assert name in ("alpha160s", "alpha256s")
source = H / (name + "-draft") / (name + "_batch.c")
text = source.read_text()
prf = "hash52x4" if name == "alpha160s" else "hash64x4"
thash = "hash72x4" if name == "alpha160s" else "hash96x4"
old = f"    if (count==4) {prf}(result,addr,secret);\n"
new = old + f"""    else if (count>1) {{
        uint32_t addresses[4][8] = {{{{0}}}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        {prf}(result,addresses,secret);
    }}
"""
assert text.count(old) == 1
text = text.replace(old, new)
old = f"    if (count==4) {thash}(result,addr,in,pub_seed);\n"
new = old + f"""    else if (count>1) {{
        uint32_t addresses[4][8] = {{{{0}}}};
        unsigned char value[4][SPX_N] = {{{{0}}}};
        memcpy(addresses,addr,count*sizeof(addresses[0]));
        memcpy(value,in,count*SPX_N);
        {thash}(result,addresses,value,pub_seed);
    }}
"""
assert text.count(old) == 1
text = text.replace(old, new)
text = text.replace("partial batches use typed fallback", "partial groups stage inactive lanes locally")
dest = H / (name + "-partial-draft")
dest.mkdir()
(dest / (name + "_batch.c")).write_text(text)
(dest / (name + "_batch.h")).write_bytes(source.with_suffix(".h").read_bytes())
headers = R / "vendor/ngcc/sign-04/Implementations/Reference_Implementation" / ("CEDRUSALPHA-" + name[5:])
run(dest, "shape-compile", ["clang", "-O2", "-std=gnu11", "-fPIC",
    "-I" + str(headers), "-I" + str(dest), "-c", dest / (name + "_batch.c"),
    "-o", dest / "kernel.o"])
save(dest / "draft-origin.json", dict(status="DRAFT_COMPILED_NOT_VERIFIED",
    source=str(source), source_sha256=sha(source),
    kernel_sha256=sha(dest / (name + "_batch.c")),
    changed_scope="Counts 2 and 3 use four-lane SM3 with locally zeroed inactive lanes; full groups and scalar count 1 retain their existing path.",
    prerequisites="Original profile actual-workspace acceptance and prior raw preservation; independent guarded draft proof; full API/KAT, three-way timing, parent/main gates."))
print("ALPHA S PARTIAL DRAFT COMPILED", name, flush=True)
