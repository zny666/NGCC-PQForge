"""Alternative SHA3 leaf: banked rho destinations and two-XAR theta effects."""


def assembly(symbol):
    lines = [
        "/* 3x8 caller-saved SIMD state. Rho switches row2 register banks.",
        " * Theta E=rot20(P xor rot36(P)); two XAR instructions per pair.",
        " * x0 state, x1 constants, w2 rounds; no calls or stack. */",
        "#ifdef __APPLE__", f"#define LEAF _{symbol}", "#else", f"#define LEAF {symbol}",
        "#endif", ".text", ".p2align 4", ".globl LEAF", "LEAF:",
        "    cbz w2, 2f", "    movi v31.2d, #0"]
    registers = list(range(8))+list(range(16, 20))
    for i in range(0, 12, 2):
        lines.append(f"    ldp q{registers[i]}, q{registers[i+1]}, [x0, #{i*16}]")
    lines += ["1:", "    ldr x3, [x1], #8", "    fmov d24, x3",
              "    eor v0.16b, v0.16b, v24.16b"]
    for i in range(4):
        for a, b, c in ((i, i+4, i+16), (i+4, i+16, i), (i+16, i, i+4)):
            lines.append(f"    bcax v{a}.16b, v{a}.16b, v{c}.16b, v{b}.16b")
    def rho(source, destination):
        for i, (a, b) in enumerate(((6, 7), (7, 4), (4, 5), (5, 6))):
            lines.append(f"    ext v{24+i}.16b, v{a}.16b, v{b}.16b, #8")
        for i in range(4):
            lines.append(f"    xar v{4+i}.2d, v{24+i}.2d, v31.2d, #61")
        for i in range(4):
            lines.append(f"    ext v{destination+i}.16b, v{source+(i+1)%4}.16b, v{source+(i+2)%4}.16b, #8")
    rho(16, 20)
    for i in range(4):
        lines.append(f"    eor3 v{24+i}.16b, v{i}.16b, v{4+i}.16b, v{20+i}.16b")
    for i in range(4):
        lines += [
            f"    ext v28.16b, v{24+(i-1)%4}.16b, v{24+i}.16b, #8",
            "    xar v29.2d, v28.2d, v31.2d, #28",
            "    xar v30.2d, v28.2d, v29.2d, #44"]
        for a in (i, i+4, i+20):
            lines.append(f"    eor v{a}.16b, v{a}.16b, v30.16b")
    rho(20, 16)
    lines += ["    subs w2, w2, #1", "    b.ne 1b"]
    for i in range(0, 12, 2):
        lines.append(f"    stp q{registers[i]}, q{registers[i+1]}, [x0, #{i*16}]")
    return "\n".join(lines+["2:", "    ret", ""])
