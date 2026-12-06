"""Specialize QILIN's public fixed-width absorb and output index schedules."""
from next_pair import R
import re


def source():
    text = (R/"vendor/ngcc-opt-aarch64/hash-23/hash_asm.c").read_text()
    routines = ["static uint64_t pqf_qilin_load(const unsigned char *p) {",
                "    uint64_t v; memcpy(&v, p, 8); return v;", "}",
                "static void pqf_qilin_absorb(uint64_t x[7][7], const unsigned char *p, int n) {",
                "    switch (n) {"]
    for count in (17, 25, 33):
        routines.append(f"    case {count}:")
        for j in range(count):
            routines.append(f"        x[{j%7}][{j//7}] ^= pqf_qilin_load(p + {j*8});")
        routines.append("        return;")
    routines += ["    default:", "        for (int j = 0; j < n; j++)",
                 "            x[j % 7][j / 7] ^= pqf_qilin_load(p + j * 8);",
                 "    }", "}",
                 "static void pqf_qilin_output(uint64_t x[7][7], unsigned char *p, int n) {",
                 "    switch (n) {"]
    for count in (8, 12, 16):
        routines.append(f"    case {count}:")
        for j in range(count):
            routines.append(f"        memcpy(p + {j*8}, &x[{j%7}][{j//7}], 8);")
        routines.append("        return;")
    routines += ["    default:", "        for (int j = 0; j < n; j++)",
                 "            memcpy(p + j * 8, &x[j % 7][j / 7], 8);",
                 "    }", "}", ""]
    marker = "int CryptHash("
    assert text.count(marker) == 1
    text = text.replace(marker, "\n".join(routines)+"\n"+marker)
    pattern = re.compile(
        r"(?P<indent> +)for \(int j = 0; j < rate_words; j\+\+\) \{\n"
        r" +uint64_t val;[^\n]*\n"
        r"(?: +memcpy\(&val, (?P<source1>current_msg_ptr|last_block) \+ j \* 8, 8\);\n)?"
        r" +x\[j % 7\]\[j / 7\] \^= val;\n"
        r" +\}")
    def replace(m):
        original = m.group(0)
        p = "current_msg_ptr" if "current_msg_ptr" in original else "last_block"
        return m.group("indent")+f"pqf_qilin_absorb(x, {p}, rate_words);"
    text, count = pattern.subn(replace, text)
    assert count == 3
    pattern = re.compile(
        r"    for \(int i = 0; i < digest_len_bits / 64; i\+\+\) \{\n"
        r"        uint64_t out_val = x\[i % 7\]\[i / 7\];\n"
        r"        memcpy\(digest \+ i \* 8, &out_val, 8\);\n"
        r"    \}")
    text, count = pattern.subn("    pqf_qilin_output(x, digest, digest_len_bits / 64);", text)
    assert count == 1
    return text
