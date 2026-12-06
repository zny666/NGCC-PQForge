"""Fuse QSH 64-bit XOR rotations and replace the remaining lane rotations."""
from next_pair import R
import re


def assembly():
    text = (R/"vendor/ngcc-opt-aarch64/hash-24/asm/arx64.S").read_text()
    assert not re.search(r"\b[vqd]30\b", text)
    begin = "SYM(pqf_qsh64):\n"
    assert text.count(begin) == 1
    text = text.replace(begin, begin+"#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)\n    movi v30.16b, #0\n#endif\n")
    fused = re.compile(r"    eor (v\d+)\.16b, \1\.16b, (v\d+)\.16b\n"
                       r"    shl (v\d+)\.2d, \1\.2d, #(\d+)\n"
                       r"    sri \3\.2d, \1\.2d, #(\d+)\n"
                       r"    mov \1\.16b, \3\.16b\n")
    def replace_fused(m):
        src, other, temp, left, right = m.groups()
        assert src != other and int(left)+int(right) == 64
        return ("#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)\n"
                f"    xar {src}.2d, {src}.2d, {other}.2d, #{right}\n"
                "#else\n"+m.group(0)+"#endif\n")
    text, count = fused.subn(replace_fused, text)
    assert count == 128
    # Do not rewrite the original instructions inside the forced fallback.
    pattern = re.compile(r"    shl (v\d+)\.2d, (v\d+)\.2d, #(\d+)\n    sri \1\.2d, \2\.2d, #(\d+)\n")
    chunks = text.split("#endif\n")
    rotations = 0
    for i, chunk in enumerate(chunks):
        prefix, sep, fallback = chunk.partition("#else\n")
        def replace(m):
            nonlocal rotations
            dest, src, left, right = m.groups()
            assert int(left)+int(right) == 64
            rotations += 1
            return ("#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_QSH_FORCE_NEON)\n"
                    f"    xar {dest}.2d, {src}.2d, v30.2d, #{right}\n"
                    "#else\n"+m.group(0)+"#endif\n")
        chunks[i] = pattern.sub(replace, prefix)+sep+fallback
    assert rotations == 96
    return "#endif\n".join(chunks)
