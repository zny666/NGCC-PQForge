"""Extend only the 1024 entry; preserve the promoted 512 entry and files."""
import copy
import shutil
from driver import HEAD, L, overlay, ref, save, sha

base = overlay()
before = {str(p.relative_to(base)): sha(p) for p in base.rglob("*") if p.is_file()}
config = __import__("json").loads((base / "implementation.json").read_text())
old = copy.deepcopy(config)
shutil.copy2(L / "forward.S", base / "asm/forward1024.S")
original = (ref("candidate") / "ntt.c").read_text()
include = '#include "ntttable.h"\n'
assert original.count(include) == 1
text = original.replace(include, include + "\nextern void yy1024_forward4(uint32_t *, uint32_t *, unsigned long, uint32_t);\n")
start = "            for (unsigned j = j1; j < j2; j++) {                         \\\n"
stop = "            }                                                            \\\n"
forward_start = text.index("qntt_forward_partial(")
forward_end = text.index("\nvoid\nqntt_forward(", forward_start)
assert text[forward_start:forward_end].count(start) == 1
pos = text.index(start, forward_start)
end = text.index(stop, pos) + len(stop)
body = text[pos:end]
replacement = (
    "            if (ht >= 4) {                                           \\\n"
    "                yy1024_forward4(a + j1, a + j2, ht, s);                \\\n"
    "            } else {                                                 \\\n"
    + body +
    "            }                                                        \\\n")
text = text[:pos] + replacement + text[end:]
(base / "glue/ntt1024.c").write_text(text)
config["parameters"].append("yuanyang-1024")
config["assembly"].append("asm/forward1024.S")
config["overrides"]["yuanyang-1024"] = {
    "replace": {"src/yuanyang-1024/ntt.c": "glue/ntt1024.c"},
    "include_dirs": [], "add": [], "defines": []}
save(base / "implementation.json", config)
assert config["overrides"]["yuanyang-512"] == old["overrides"]["yuanyang-512"]
for name, digest in before.items():
    if name != "implementation.json":
        assert sha(base / name) == digest
save(L / "scope-proof.json", {
    "head": HEAD, "physical_parameter": "yuanyang-1024",
    "reference_metadata_instance": "YuanYang-KEM",
    "original": sha(ref("candidate") / "ntt.c"), "glue": sha(base / "glue/ntt1024.c"),
    "source_copy_transform": "one extern and one wide forward-stage dispatch",
    "unchanged_suffix": text.split(replacement)[1] == original.split(body)[1],
    "partial_logn": "1..10; n power of two; ht=512..4 assembly, ht=2/1 original scalar",
    "range": "canonical [0,2147352576]; every multiply/add/sub reduces, no deferred reduction",
    "bounds": "(q-1)^2+(2^32-1)*q < 2^64; post-shift <2q; q<2^31",
    "root": "1024 table psi=1606082042, bitrev10; source comment says 512 and is stale",
    "preserved_512_files_sha256": {k:v for k,v in before.items() if k != "implementation.json"},
    "preserved_512_config": old,
    "behavior": "all API, PRNG, 255-attempt keygen, parity/invertibility rejections unchanged",
    "known_reference_limit": "qntt_inverse_residue uses 512-style first stage even for 1024; unchanged and not claimed as a correct 1024 inverse"})
save(L / "checkpoint.json", {"phase": "approach-1-prepared", "head": HEAD,
    "parameter": "yuanyang-1024", "approaches": 1, "formal_campaigns_completed": 0})
