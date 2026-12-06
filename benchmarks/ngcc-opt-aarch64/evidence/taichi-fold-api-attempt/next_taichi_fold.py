"""Fold TaiChi vector addresses and pair scalar row loads, retaining XAR."""
from next_taichi_xar import assembly as rotation_assembly
import re


def assembly():
    text = rotation_assembly()
    pattern = re.compile(r"    add x17, (x0|sp), #(\d+)\n    (ldr|str) q(\d+), \[x17\]\n")
    def fold(m):
        base, offset, op, register = m.groups()
        offset = int(offset)
        if offset%16 == 0:
            return f"    {op} q{register}, [{base}, #{offset}]\n"
        assert 0 <= offset <= 255
        return f"    {'ldur' if op == 'ldr' else 'stur'} q{register}, [{base}, #{offset}]\n"
    text, count = pattern.subn(fold,text)
    assert count == 24
    pairs = re.compile(r"    ldr x2, \[sp, #(\d+)\]\n"
                       r"    ldr x3, \[sp, #(\d+)\]\n"
                       r"    ldr x4, \[sp, #(\d+)\]\n"
                       r"    ldr x5, \[sp, #(\d+)\]\n")
    def pair(m):
        a,b,c,d = map(int,m.groups())
        assert (b,c,d) == (a+8,a+16,a+24)
        return f"    ldp x2, x3, [sp, #{a}]\n    ldp x4, x5, [sp, #{c}]\n"
    text, count = pairs.subn(pair,text)
    assert count == 6
    return text
