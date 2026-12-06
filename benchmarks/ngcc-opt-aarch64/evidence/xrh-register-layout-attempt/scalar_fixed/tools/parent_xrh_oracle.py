"""Independent GF(32) matrix and Boolean truth-table XRH1280 verifier."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import random
import re
import sys

MASK = (1 << 64) - 1
# Four-by-four matrix over GF(2)[x]/(x^5+x^2+1), derived algebraically
# from the submitted in-place MDS network. Polynomial 2 denotes x.
MATRIX = ((1, 3, 2, 2), (4, 6, 3, 1), (4, 4, 1, 3), (3, 1, 2, 3))


def truth(value):
    # Evaluate the submitted Boolean function on individual bits.
    a, b, c, d, e = ((value >> i) & 1 for i in range(5))
    t0, t1, t2 = a ^ b, c ^ e, a | c
    t3 = 1 ^ t0
    t4 = d ^ t3
    t5 = t1 ^ (b & e)
    outputs = ((((a ^ e) & t3) ^ (e & t1)) ^ (c & t4),
               (t2 ^ (a & e)) ^ (b | (d ^ t5)),
               (c ^ (d & t1)) ^ ((a ^ e) | t4),
               (b ^ t2) ^ (d & t1), (d ^ t5) ^ (c & t4))
    return sum(bit << i for i, bit in enumerate(outputs))


TABLE = tuple(truth(i) for i in range(32))


def sbox(group):
    output = [0] * 5
    for value, image in enumerate(TABLE):
        positions = MASK
        for i in range(5):
            positions &= group[i] if (value >> i) & 1 else MASK ^ group[i]
        for i in range(5):
            if (image >> i) & 1:
                output[i] |= positions
    return output


def multiply(group, coefficient):
    output = [0] * 5
    for degree in range(3):
        if coefficient & (1 << degree):
            output = [a ^ b for a, b in zip(output, group)]
        group = [group[4], group[0], group[1] ^ group[4], group[2], group[3]]
    return output


def mds(state):
    groups = [state[5 * i:5 * i + 5] for i in range(4)]
    output = []
    for row in MATRIX:
        group = [0] * 5
        for coefficient, source in zip(row, groups):
            group = [a ^ b for a, b in zip(group, multiply(source, coefficient))]
        output.extend(group)
    return output


def rotate_cells(word, width, distance):
    cell_mask = (1 << width) - 1
    result = 0
    for offset in range(0, 64, width):
        cell = (word >> offset) & cell_mask
        image = ((cell << distance) | (cell >> (width - distance))) & cell_mask
        result |= image << offset
    return result


def shift(state, phase, inverse=False):
    result = list(state)
    width = (4, 16, 64)[phase]
    for row in range(1, 4):
        distance = row * width // 4
        if inverse:
            distance = width - distance
        for i in range(5 * row, 5 * row + 5):
            result[i] = rotate_cells(state[i], width, distance)
    return result


def permutation(state, first, last, constants):
    for round_number in range(first, last):
        state = sum((sbox(state[i:i + 5]) for i in range(0, 20, 5)), [])
        state = mds(state)
        state = sum((sbox(state[i:i + 5]) for i in range(0, 20, 5)), [])
        state = shift(state, round_number % 3)
        state = mds(state)
        state = shift(state, round_number % 3, inverse=True)
        state[0] ^= constants[round_number]
    return state


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    identity, installed, candidate, destination = sys.argv[1:]
    assert identity in ("hash-28", "hash-29")
    algorithm = {"hash-28": "XRH-1", "hash-29": "XRH-2"}[identity]
    source = Path("/Users/bytedance/dev/PQForge/vendor/ngcc") / identity / algorithm / \
        "Implementations/Reference_Implementation" / (algorithm + "-512") / \
        "CryptHash_AlgorithmInstance.c"
    text = source.read_text()
    table_text = text.split("const uint64_t ROUND_CONSTANTS[24] = {", 1)[1].split("};", 1)[0]
    constants = [int(value, 16) for value in re.findall(r"0x([0-9a-f]+)ULL", table_text)]
    assert len(constants) == 24
    libraries = []
    for filename in (installed, candidate):
        lib = C.CDLL(str(Path(filename).resolve(strict=True)), mode=C.RTLD_LOCAL)
        lib.XRH1280.argtypes = [C.c_int, C.c_int, C.POINTER(C.c_uint64)]
        lib.XRH1280.restype = None
        libraries.append(lib)
    cases = [[0] * 20, [MASK] * 20]
    for bit in range(1280):
        state = [0] * 20
        state[bit // 64] = 1 << (bit % 64)
        cases.append(state)
    rng = random.Random(0x58524804)
    cases += [[rng.getrandbits(64) for _ in range(20)] for _ in range(48)]
    intervals = [(0, 0), (9, 9), (24, 24), (0, 1), (1, 2), (2, 3),
                 (0, 9), (9, 18), (0, 18), (0, 24), (1, 24), (2, 24),
                 (7, 13), (19, 24)]
    checks = 0
    observed = hashlib.sha256()
    for index, state in enumerate(cases):
        # Every basis bit covers all three phases separately; varied states
        # also exercise the full public interval and EDMC split intervals.
        selected = intervals if index < 2 or index >= 1282 else [(0, 1), (1, 2), (2, 3)]
        for first, last in selected:
            expected = permutation(list(state), first, last, constants)
            for lib in libraries:
                storage = (C.c_uint64 * 28)(*([0xA5A5A5A5A5A5A5A5] * 4 + state +
                                             [0xA5A5A5A5A5A5A5A5] * 4))
                pointer = C.cast(C.byref(storage, 4 * 8), C.POINTER(C.c_uint64))
                lib.XRH1280(first, last, pointer)
                assert list(storage)[:4] == [0xA5A5A5A5A5A5A5A5] * 4
                assert list(storage)[24:] == [0xA5A5A5A5A5A5A5A5] * 4
                assert list(storage)[4:24] == expected, (index, first, last)
            observed.update(b"".join(word.to_bytes(8, "little") for word in expected))
            checks += 1
    result = {"status": "PASS", "id": identity, "paired_permutation_checks": checks,
              "states": len(cases), "basis_bits": 1280, "intervals": intervals,
              "matrix_gf32": MATRIX, "sbox_truth_table": TABLE,
              "oracle_scope": "Independent GF(32) matrix multiplication, individual-bit S-box truth table and cell rotation model; source-bound round constants.",
              "reference_source_sha256": sha(source),
              "libraries": [{"path": str(Path(p).resolve()), "sha256": sha(p)}
                            for p in (installed, candidate)],
              "oracle_output_sha256": observed.hexdigest()}
    Path(destination).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: result[key] for key in ("status", "id", "paired_permutation_checks")}))


if __name__ == "__main__":
    main()
