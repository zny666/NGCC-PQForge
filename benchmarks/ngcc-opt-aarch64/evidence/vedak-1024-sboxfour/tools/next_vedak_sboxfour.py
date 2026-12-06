"""Interleave four independent nibble substitution chains per 64-byte iteration."""
from next_pair import R


def source(name):
    text = (R/"vendor/ngcc-opt-aarch64/hash-27/asm"/name).read_text()
    start = text.index("    mov w2, #20")
    end = text.index("    ret", start)
    lines = ["    mov w2, #5", ".Lloop:", "    ldp q2, q4, [x0]",
             "    ldp q6, q16, [x0, #32]"]
    regs = ((2,3),(4,5),(6,7),(16,17))
    for high, low in regs:
        lines.append(f"    and v{low}.16b, v{high}.16b, v1.16b")
    for high, low in regs:
        lines.append(f"    ushr v{high}.16b, v{high}.16b, #4")
    for high, low in regs:
        lines.append(f"    tbl v{low}.16b, {{v0.16b}}, v{low}.16b")
    for high, low in regs:
        lines.append(f"    tbl v{high}.16b, {{v0.16b}}, v{high}.16b")
    for high, low in regs:
        lines.append(f"    shl v{high}.16b, v{high}.16b, #4")
    for high, low in regs:
        lines.append(f"    orr v{high}.16b, v{high}.16b, v{low}.16b")
    lines += ["    stp q2, q4, [x0]", "    stp q6, q16, [x0, #32]",
              "    add x0, x0, #64", "    subs w2, w2, #1", "    b.ne .Lloop"]
    return text[:start]+"\n".join(lines)+"\n"+text[end:]
