"""Materialize QSH's immutable initial chaining states from its independent model."""
from next_pair import R
from next_qsh_model import qsh_model
import re


def states():
    return {bits: qsh_model([iv]+[0]*63, w, rounds)
            for bits, (w, rounds, iv) in
            {512: (32, 9, 17), 768: (64, 18, 1), 1024: (64, 18, 7)}.items()}


def source():
    text = (R/"vendor/ngcc-opt-aarch64/hash-24/hash_asm.c").read_text()
    pattern = re.compile(
        r"static void initial_state\(uint64_t \*H0, const qsh_params \*P\)\n\{\n"
        r".*?\n\}", re.S)
    match = pattern.search(text)
    assert match
    original = match.group(0)
    lines = ["/* Immutable variant states; see independent model in validation evidence. */"]
    for bits, words in states().items():
        assert len(words) == 64
        lines.append(f"static const uint64_t pqf_qsh_initial_{bits}[U] = {{")
        for i in range(0, 64, 4):
            lines.append("    "+", ".join(f"UINT64_C(0x{w:016x})" for w in words[i:i+4])+",")
        lines.append("};")
    lines += ["static void initial_state(uint64_t *H0, const qsh_params *P)", "{",
              "#ifdef PQF_QSH_DYNAMIC_INITIAL_STATE",
              original[original.index("{")+1:original.rindex("}")].strip(),
              "#else",
              "    const uint64_t *initial = P->n == 512 ? pqf_qsh_initial_512 :",
              "                              P->n == 768 ? pqf_qsh_initial_768 : pqf_qsh_initial_1024;",
              "    memcpy(H0, initial, U * sizeof(uint64_t));",
              "#endif", "}"]
    return text[:match.start()]+"\n".join(lines)+text[match.end():]
