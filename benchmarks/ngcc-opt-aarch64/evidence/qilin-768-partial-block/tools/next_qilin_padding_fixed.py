"""Correct the constant spelling in the frozen QILIN partial-block candidate."""
from next_qilin_padding import source as original_source


def source():
    text = original_source()
    assert text.count("UINT64_C(1)") == 1
    return text.replace("UINT64_C(1)", "1ULL")
