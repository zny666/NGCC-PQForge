"""Pack pairs of TaiChi nonlinear rows into NEON lanes and fuse XOR chains."""
from next_taichi_xar import assembly as rotation_assembly


def assembly():
    text = rotation_assembly()
    start = text.index("    ldr x2, [sp, #0]\n")
    end = text.index("    ldr x2, [x1], #8\n",start)
    old = text[start:end]
    assert old.count("    str x7, [x0,") == 30
    code = []
    for row in (0,2,4):
        for col in range(5):
            code += [f"    ldr d{col}, [sp, #{(row*5+col)*8}]",
                     f"    ldr d23, [sp, #{((row+1)*5+col)*8}]",
                     f"    ins v{col}.d[1], v23.d[0]"]
        code += [
            "    eor3 v6.16b, v1.16b, v2.16b, v3.16b",
            "    and v19.16b, v0.16b, v1.16b",
            "    and v20.16b, v1.16b, v2.16b",
            "    and v21.16b, v3.16b, v4.16b",
            "    eor3 v22.16b, v19.16b, v20.16b, v21.16b",
            "    eor v6.16b, v6.16b, v22.16b",
            "    eor v7.16b, v1.16b, v4.16b",
            "    and v19.16b, v0.16b, v3.16b",
            "    and v20.16b, v1.16b, v3.16b",
            "    and v21.16b, v2.16b, v4.16b",
            "    eor3 v22.16b, v19.16b, v20.16b, v21.16b",
            "    eor v7.16b, v7.16b, v22.16b",
            "    mvn v7.16b, v7.16b",
            "    eor v16.16b, v3.16b, v4.16b",
            "    and v19.16b, v1.16b, v2.16b",
            "    and v20.16b, v2.16b, v3.16b",
            "    and v21.16b, v0.16b, v4.16b",
            "    eor3 v22.16b, v19.16b, v20.16b, v21.16b",
            "    eor v16.16b, v16.16b, v22.16b",
            "    and v19.16b, v0.16b, v2.16b",
            "    and v20.16b, v1.16b, v3.16b",
            "    and v21.16b, v2.16b, v3.16b",
            "    eor3 v17.16b, v19.16b, v20.16b, v21.16b",
            "    eor v17.16b, v17.16b, v4.16b",
            "    and v19.16b, v2.16b, v3.16b",
            "    and v20.16b, v1.16b, v4.16b",
            "    eor3 v18.16b, v0.16b, v19.16b, v20.16b",
        ]
        for col, reg in enumerate((6,7,16,17,18)):
            lo = (10*(row*5+col+1)%31-1)*8
            hi = (10*((row+1)*5+col+1)%31-1)*8
            code += [f"    str d{reg}, [x0, #{lo}]",
                     f"    umov x2, v{reg}.d[1]", f"    str x2, [x0, #{hi}]"]
    new = ("#if defined(__ARM_FEATURE_SHA3) && !defined(PQF_TAICHI_FORCE_NEON)\n"
           +"\n".join(code)+"\n#else\n"+old+"#endif\n")
    return text[:start]+new+text[end:]
