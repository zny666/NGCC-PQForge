"""TaiChi lane rotations with FEAT_SHA3 and a forced AdvSIMD fallback."""
from next_pair import R
import re


def assembly():
    text = (R/"vendor/ngcc-opt-aarch64/hash-25/asm/permutation.S").read_text()
    assert not re.search(r"\b[vqd]30\b", text)
    begin = "    sub sp, sp, #256\n"
    assert text.count(begin) == 1
    text = text.replace(begin, begin+"#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)\n    movi v30.16b, #0\n#endif\n")
    pattern = re.compile(r"    shl (v\d+)\.2d, (v\d+)\.2d, #(\d+)\n    sri \1\.2d, \2\.2d, #(\d+)\n")
    def replace(m):
        dest, src, left, right = m.groups()
        assert int(left)+int(right) == 64
        return ("#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)\n"
                f"    xar {dest}.2d, {src}.2d, v30.2d, #{right}\n"
                "#else\n"+m.group(0)+"#endif\n")
    text, count = pattern.subn(replace, text)
    assert count == 48
    return text
