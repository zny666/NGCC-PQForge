"""Draft six three-input XOR fusions per MOZI round, preserving NEON fallback."""
from next_pair import R

def assembly():
    text=(R/"vendor/ngcc-opt-aarch64/hash-20/asm/mozi.S").read_text()
    begin=text.index("    eor \\c0\\().16b, \\c0\\().16b, \\d0\\().16b")
    end=text.index("    mozi_rotate4",begin)
    prefix,suffix=text[:begin],text[end:]
    text=text[begin:end]
    pairs=(
        ("b0","b3","c1"),("d0","d3","a1"),
        ("a0","a3","b1"),("c0","c3","d1"),
        ("a3","a2","b0"),("c3","c2","d0"))
    for dest,first,second in pairs:
        first_line=f"    eor \\{dest}\\().16b, \\{dest}\\().16b, \\{first}\\().16b\n"
        second_line=f"    eor \\{dest}\\().16b, \\{dest}\\().16b, \\{second}\\().16b\n"
        assert text.count(first_line)==text.count(second_line)==1
        assert text.index(first_line)<text.index(second_line)
        replacement=(f"#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_MOZI_FORCE_NEON)\n"
                     f"    eor3 \\{dest}\\().16b, \\{dest}\\().16b, \\{first}\\().16b, \\{second}\\().16b\n"
                     "#else\n"+first_line+"#endif\n")
        text=text.replace(first_line,replacement)
        text=text.replace(second_line,"#if !defined(__ARM_FEATURE_SHA3) || defined(PQF_MOZI_FORCE_NEON)\n"+second_line+"#endif\n")
    return prefix+text+suffix
