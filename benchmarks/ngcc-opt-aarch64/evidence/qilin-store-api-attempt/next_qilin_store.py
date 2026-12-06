"""Eliminate temporary vector copies before QILIN scratch-state stores."""
from next_qilin_fold import assembly as folded
import re


def assembly():
    text = folded()
    pattern = re.compile(
        r"    mov v29\.16b, v(\d+)\.16b\n"
        r"(    add x17, sp, #\d+\n)?"
        r"    (str|stur) ([qd])29, (\[[^\n]+\])\n")
    def direct(m):
        register, address, op, width, operand = m.groups()
        return (address or "") + f"    {op} {width}{register}, {operand}\n"
    text, count = pattern.subn(direct, text)
    assert count == 28
    assert not re.search(r"    mov v29\.16b,", text)
    assert len(re.findall(r"^    xar ", text, re.M)) == 64
    return text
