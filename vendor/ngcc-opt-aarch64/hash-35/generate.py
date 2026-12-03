#!/usr/bin/env python3
"""Mechanical, auditable AES-only transformation of the frozen reference files."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
OPT = ROOT / "vendor/ngcc-opt-aarch64"
REF = ROOT / "vendor/ngcc"


def body(text, name, replacement):
    match = re.search(r"\b" + name + r"\s*\([^;{}]*\)[^{;]*\{", text)
    if not match:
        raise ValueError(name)
    start = match.end()
    depth, end = 1, start
    while depth:
        depth += (text[end] == "{") - (text[end] == "}")
        end += 1
    return text[:start] + "\n" + replacement + "\n" + text[end - 1:]


def emit(identity, name, text):
    path = OPT / identity / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def config(identity, parameters, replacements):
    emit(identity, "implementation.json", json.dumps({
        "schema": 1, "id": identity, "parameters": parameters,
        "required_features": ["FEAT_AES"] + (["FEAT_SHA3"] if identity == "hash-11" else []),
        "assembly": ["asm/aes.S"], **replacements,
    }, indent=2) + "\n")


def assembly(symbol, instructions):
    return f"""/* Native AES round: AESE with zero, AESMC, then post-round XOR. */
#ifdef __APPLE__
#define FN _{symbol}
#else
#define FN {symbol}
#endif
.text
.p2align 4
.globl FN
FN:
{instructions}
    ret
"""


def main():
    wish = next((REF / "hash-35").rglob("Wish512_reference/wish.c")).read_text()
    wish = "extern void wish_aes_lanes(void *, unsigned);\n" + wish
    wish = re.sub(
        r"for \(unsigned j = 0; j < num_lanes; \+\+j\)\{\s*AESR\(state\[j\]\);\s*\}",
        "wish_aes_lanes(state, num_lanes);", wish)
    if wish.count("wish_aes_lanes(state, num_lanes)") != 2:
        raise ValueError("Wish AES loops")
    emit("hash-35", "wish_asm.c", wish)
    emit("hash-35", "asm/aes.S", assembly("wish_aes_lanes", """    movi v7.16b, #0
1:
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    aese v0.16b, v7.16b
    aese v1.16b, v7.16b
    aese v2.16b, v7.16b
    aese v3.16b, v7.16b
    aesmc v0.16b, v0.16b
    aesmc v1.16b, v1.16b
    aesmc v2.16b, v2.16b
    aesmc v3.16b, v3.16b
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    add x0, x0, #64
    subs w1, w1, #4
    b.ne 1b"""))
    config("hash-35", ["Wish512", "Wish1024"],
           {"default": {"replace": {"wish.c": "wish_asm.c"}}})

    pavelor = next((REF / "hash-22").rglob("Pavelor-512/CryptHash_AlgorithmInstance.c")).read_text()
    pavelor = "extern void pavelor_paff(void *, const void *);\n" + pavelor
    pavelor = body(pavelor, "paff", "    pavelor_paff(s, RC);")
    emit("hash-22", "pavelor_asm.c", pavelor)
    pairs = [(19, 1), (4, 0), (6, 3), (17, 4), (9, 5), (0, 2),
             (13, 7), None, (8, 9), (5, 10), (15, 6), (10, 12),
             (16, 13), (3, 14), (12, 15), (14, 16), (18, 17),
             (7, 18), (2, 19), (1, 11)]
    lines = ["    sub sp, sp, #320", "    mov w2, #24",
             "    movi v7.16b, #0", "1:", "    ldr q6, [x1], #16"]
    for i, pair in enumerate(pairs):
        if pair is None:
            lines += ["    ldr q0, [x0, #128]", "    eor v0.16b, v0.16b, v6.16b"]
        else:
            a, k = pair
            lines += [f"    ldr q0, [x0, #{a * 16}]",
                      f"    ldr q1, [x0, #{k * 16}]",
                      "    aese v0.16b, v7.16b", "    aesmc v0.16b, v0.16b",
                      "    eor v0.16b, v0.16b, v1.16b"]
        lines += [f"    str q0, [sp, #{i * 16}]"]
    for i in range(0, 320, 32):
        lines += [f"    ldp q0, q1, [sp, #{i}]", f"    stp q0, q1, [x0, #{i}]"]
    lines += ["    subs w2, w2, #1", "    b.ne 1b", "    add sp, sp, #320"]
    emit("hash-22", "asm/aes.S", assembly("pavelor_paff", "\n".join(lines)))
    config("hash-22", ["Pavelor-512", "Pavelor-768", "Pavelor-1024"],
           {"default": {"replace": {"CryptHash_AlgorithmInstance.c": "pavelor_asm.c"}}})

    garnet_dir = REF / "hash-11/Garnet/Implementations/API_CryptHash/Implementations/Reference_Implementation/Garnet"
    variants = ["Garnet_512_512.c", "Garnet_512_640.c", "Garnet_512_768.c",
                "Garnet_512_896.c", "Garnet_512.c", "Garnet_768.c", "Garnet_1024.c"]
    for name in variants:
        text = (garnet_dir / name).read_text()
        text = ("extern void garnet_aes_lanes(void *, const void *);\n"
                "extern void garnet_round(void *, const void *, const void *);\n"
                "extern void garnet_many(void *, const void *, const void *, unsigned, unsigned);\n") + text
        subword = "subword_4x4_st" if name in ("Garnet_768.c", "Garnet_1024.c") else "subword_4x4"
        text = body(text, subword, "    garnet_aes_lanes(state, &key);")
        permutation = "permutation_p_4x4_st" if subword.endswith("_st") else "permutation_p_4x4"
        indices = [f"Fibonacci_4x4[round][{i}]" + (".v[0]" if name == "Garnet_512.c" else "")
                   for i in range(3)]
        text = body(text, permutation, "    const uint64_t c[3] = {" + ", ".join(indices) +
                    "};\n    garnet_round(state, &key, c);")
        def batch(match):
            count, key = match.group(2), match.group(3)
            stride = 48 if name == "Garnet_512.c" else 24
            return f"garnet_many(state, &{key}, Fibonacci_4x4, {count}, {stride});"
        loop = r"for\s*\(\s*([ij])\s*=\s*0;\s*\1\s*<\s*(\d+);\s*\1\+\+\s*\)\s*"
        call = permutation + r"\(state,\s*(\w+),\s*\1\);"
        text, batches = re.subn(loop + r"\{\s*" + call + r"\s*\}", batch, text)
        text, bare = re.subn(loop + call, batch, text)
        batches += bare
        if batches != 4:
            raise ValueError(f"{name}: expected four fixed round loops, got {batches}")
        emit("hash-11", name, text)
    emit("hash-11", "asm/aes.S", assembly("garnet_aes_lanes", """    ldr q6, [x1]
    movi v7.16b, #0
    mov w2, #4
1:
    ldp q0, q1, [x0]
    ldp q2, q3, [x0, #32]
    aese v0.16b, v7.16b
    aese v1.16b, v7.16b
    aese v2.16b, v7.16b
    aese v3.16b, v7.16b
    aesmc v0.16b, v0.16b
    aesmc v1.16b, v1.16b
    aesmc v2.16b, v2.16b
    aesmc v3.16b, v3.16b
    eor v0.16b, v0.16b, v6.16b
    eor v1.16b, v1.16b, v6.16b
    eor v2.16b, v2.16b, v6.16b
    eor v3.16b, v3.16b, v6.16b
    stp q0, q1, [x0]
    stp q2, q3, [x0, #32]
    add x0, x0, #64
    subs w2, w2, #1
    b.ne 1b"""))
    # A register-resident round. 2*(a^b) is computed once per output, using
    # the exact MC/MD reduction polynomials from the frozen implementation.
    regs = list(range(8)) + list(range(16, 24))
    lines = []
    for i, reg in enumerate(regs):
        lines.append(f"    ldr q{reg}, [x0, #{16 * i}]")
    lines += ["    ldr q24, [x1]", "    movi v25.16b, #0"]
    for reg in regs:
        lines += [f"    aese v{reg}.16b, v25.16b",
                  f"    aesmc v{reg}.16b, v{reg}.16b",
                  f"    eor v{reg}.16b, v{reg}.16b, v24.16b"]

    def mix_quad(indices):
        r = [regs[i] for i in indices]
        code = [f"    eor3 v24.16b, v{r[0]}.16b, v{r[1]}.16b, v{r[2]}.16b",
                f"    eor v24.16b, v24.16b, v{r[3]}.16b"]
        for i in range(4):
            t = 25 + i
            code.append(f"    eor v{t}.16b, v{r[i]}.16b, v{r[(i + 1) % 4]}.16b")
        for i in range(4):
            t = 25 + i
            code += [f"    sshr v31.2d, v{t}.2d, #63",
                     "    ext v31.16b, v31.16b, v31.16b, #8",
                     "    and v31.16b, v31.16b, v30.16b",
                     f"    shl v{t}.2d, v{t}.2d, #1",
                     f"    eor v{t}.16b, v{t}.16b, v31.16b"]
        for i in range(4):
            code.append(f"    eor3 v{r[i]}.16b, v{25 + i}.16b, v{r[i]}.16b, v24.16b")
        return code

    lines += ["    mov x3, #0x87", "    fmov d30, x3", "    mov x3, #1", "    ins v30.d[1], x3"]
    for col in range(4):
        lines += mix_quad([col, col + 4, col + 8, col + 12])
    lines += ["    ldr d24, [x2]", "    ldr d25, [x2, #8]", "    ldr d26, [x2, #16]",
              f"    eor v{regs[7]}.16b, v{regs[7]}.16b, v24.16b",
              f"    eor v{regs[11]}.16b, v{regs[11]}.16b, v25.16b",
              f"    eor v{regs[15]}.16b, v{regs[15]}.16b, v26.16b",
              "    mov x3, #0x8005", "    movk x3, #0x2000, lsl #16", "    fmov d30, x3",
              "    mov x3, #1", "    ins v30.d[1], x3"]
    for col in range(4):
        lines += mix_quad([row * 4 + (col + row) % 4 for row in range(4)])
    for i, reg in enumerate(regs):
        lines.append(f"    str q{reg}, [x0, #{16 * i}]")
    with (OPT / "hash-11/asm/aes.S").open("a") as file:
        file.write(assembly("garnet_round", "\n".join(lines)).replace("#define FN", "#undef FN\n#define FN"))
        many = lines[:16] + ["    cmp w4, #48", "    cset x6, eq",
                             "    lsl x6, x6, #3", "    add x6, x6, #8",
                             "    lsl x7, x6, #1", "1:"] + lines[16:-16]
        # x3 is the round count and x4 the constant-row stride in this entry.
        many = [line.replace("x3", "x5") if "x3" in line else line for line in many]
        # Only the capacity-1024 512 profile uses 128-bit constant entries.
        many = [line for line in many if line not in
                ("    ldr d25, [x2, #8]", "    ldr d26, [x2, #16]")]
        index = many.index("    ldr d24, [x2]") + 1
        many[index:index] = ["    ldr d25, [x2, x6]", "    ldr d26, [x2, x7]"]
        many += ["    add x2, x2, x4", "    subs w3, w3, #1", "    b.ne 1b"] + lines[-16:]
        file.write(assembly("garnet_many", "\n".join(many)).replace("#define FN", "#undef FN\n#define FN"))
    labels = ["Garnet_512_Cap512", "Garnet_512_Cap640", "Garnet_512_Cap768",
              "Garnet_512_Cap896", "Garnet_512_Cap1024", "Garnet_768",
              "Garnet_1024", "Garnet_1024_DM4x4"]
    overrides = {}
    for i, label in enumerate(labels):
        chosen = variants[i] if i < 4 else "Garnet_512.c"
        overrides[label] = {"replace": {chosen: chosen, "Garnet_768.c": "Garnet_768.c",
                                        "Garnet_1024.c": "Garnet_1024.c"}}
    config("hash-11", labels, {"overrides": overrides})


if __name__ == "__main__":
    main()
