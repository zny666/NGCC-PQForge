"""Use dead CrossMix input bank for six-row MAnd latency scheduling."""
from next_pair import R

def assembly():
    text=(R/"vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S").read_text()
    lines=["/* v0..v11 are dead between the two CROSS bank transfers. */",
        ".macro MAND6 s0,s1,s2,s3,s4,s5,d0,d1,d2,d3,d4,d5,a,b,c",
        "    .if \\a != 0"]
    for i in range(6):lines.append(f"        ROR16 v{i}, \\s{i}, \\a")
    lines+=["    .endif"]
    for i in range(6):lines.append(f"    ROR16 v{i+6}, \\s{i}, \\b")
    lines+=["    .if \\a == 0"]
    for i in range(6):lines.append(f"        and v{i}.16b, \\s{i}\\().16b, v{i+6}.16b")
    lines+=["    .else"]
    for i in range(6):lines.append(f"        and v{i}.16b, v{i}.16b, v{i+6}.16b")
    lines+=["    .endif","    .if \\c == 0"]
    for i in range(6):lines.append(f"        XOR3 \\d{i}, \\d{i}, v{i}, \\s{i}")
    lines+=["    .else"]
    for i in range(6):lines.append(f"        ROR16 v{i+24}, \\s{i}, \\c")
    for i in range(6):lines.append(f"        XOR3 \\d{i}, \\d{i}, v{i}, v{i+24}")
    lines+=["    .endif",".endm",""]
    marker=".macro LEFT a,b,c"
    assert text.count(marker)==1
    text=text.replace(marker,"\n".join(lines)+"\n"+marker)
    for name,s,d in (("LEFT",12,18),("RIGHT",18,12)):
        old=f".macro {name} a,b,c\n"+"".join(
            f"    MAND2 v{s+i},v{d+i},v{s+i+1},v{d+i+1},\\a,\\b,\\c\n" for i in (0,2,4))+".endm"
        new=f".macro {name} a,b,c\n    MAND6 "+",".join([f"v{s+i}" for i in range(6)]+[f"v{d+i}" for i in range(6)]+["\\a","\\b","\\c"])+"\n.endm"
        assert text.count(old)==1;text=text.replace(old,new)
    return text
