"""Mechanical overlay copy, changing only the wide forward-stage dispatch."""
import shutil
from driver import HEAD, L, overlay, ref, save, sha

base = overlay()
(base / "asm").mkdir(parents=True, exist_ok=True)
(base / "glue").mkdir(exist_ok=True)
shutil.copy2(L / "forward.S", base / "asm/forward.S")
original = (ref("candidate") / "ntt.c").read_text()
include = '#include "ntttable.h"\n'
assert original.count(include) == 1
text = original.replace(include, include + "\nextern void yy512_forward4(uint32_t *, uint32_t *, unsigned long, uint32_t);\n")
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
    "                yy512_forward4(a + j1, a + j2, ht, s);                 \\\n"
    "            } else {                                                 \\\n"
    + body +
    "            }                                                        \\\n")
text = text[:pos] + replacement + text[end:]
(base / "glue/ntt.c").write_text(text)
save(base / "implementation.json", {
    "schema": 1, "id": "kem-40", "parameters": ["yuanyang-512"],
    "required_features": [], "assembly": ["asm/forward.S"],
    "overrides": {"yuanyang-512": {
        "replace": {"src/yuanyang-512/ntt.c": "glue/ntt.c"},
        "include_dirs": [], "add": [], "defines": []}}})
save(L / "scope-proof.json", {"head": HEAD, "original": sha(ref("candidate") / "ntt.c"),
     "glue": sha(base / "glue/ntt.c"), "source_copy_transform": "one extern and one wide-stage dispatch",
     "unchanged_prefix_and_suffix": text.split(replacement)[1] == original.split(body)[1],
     "partial_logn": "forward 1..9, scalar ht=1/2; original assertion unchanged",
     "range": "canonical [0,2147352576], identical unsigned Montgomery correction",
     "alias": "in-place butterflies on disjoint halves; all pointwise alias paths untouched"})
save(L / "checkpoint.json", {"phase": "approach-1-prepared", "head": HEAD,
     "id": "kem-40", "parameter": "yuanyang-512", "metadata_alias": "YuanYang-KEM",
     "approaches": 1, "formal_campaigns_completed": 0, "repository_modified": False,
     "kernel": "4-lane NEON Montgomery forward butterflies, ht>=4"})
