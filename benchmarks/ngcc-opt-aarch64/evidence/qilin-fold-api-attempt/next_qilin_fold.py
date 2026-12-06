"""Fold QILIN vector addresses and pair its contiguous scalar row loads."""
from next_pair import R
import re


def assembly():
    text = (R/"vendor/ngcc-opt-aarch64/hash-23/asm/permutation.S").read_text()
    assert len(re.findall(r"^    xar ",text,re.M)) == 64
    count = 0
    pattern = re.compile(r"    add x17, (x0|sp), #(\d+)\n    (ldr|str) q(\d+), \[x17\]\n")
    def fold(m):
        nonlocal count
        base, offset, op, register = m.groups()
        offset = int(offset)
        if offset%16 == 0:
            count += 1
            return f"    {op} q{register}, [{base}, #{offset}]\n"
        if 0 <= offset <= 255:
            count += 1
            return f"    {'ldur' if op == 'ldr' else 'stur'} q{register}, [{base}, #{offset}]\n"
        return m.group(0)
    text, sites = pattern.subn(fold,text)
    assert sites == 42 and count == 36
    rows = re.compile("".join(r"    ldr x"+str(r)+r", \[sp, #(\d+)\]\n" for r in range(2,9)))
    def pair(m):
        offsets = list(map(int,m.groups()))
        loads = sorted(zip(offsets, range(2,9)))
        assert [off for off, reg in loads] == list(range(loads[0][0],loads[0][0]+56,8))
        code = []
        for i in (0,2,4):
            offset, a = loads[i]
            second, b = loads[i+1]
            assert second == offset+8
            code.append(f"    ldp x{a}, x{b}, [sp, #{offset}]\n")
        offset, reg = loads[-1]
        code.append(f"    ldr x{reg}, [sp, #{offset}]\n")
        return "".join(code)
    text, count = rows.subn(pair,text)
    assert count == 7
    return text
