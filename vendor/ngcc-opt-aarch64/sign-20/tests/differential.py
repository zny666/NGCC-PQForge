"""父 agent 独占窗口运行的四档底层差分入口；本轮未执行。"""
import argparse
import ctypes as C
import random


PARAMS = {
    128: (127, 76, 51, 256),
    256: (251, 150, 101, 512),
    384: (370, 221, 149, 763),
    512: (491, 293, 198, 1018),
}
P = C.c_void_p
S = C.c_size_t


def load(path):
    lib = C.CDLL(str(path), mode=C.RTLD_LOCAL)
    signatures = {
        "hash_init": [P], "hash_update": [P, P, S], "hash_final": [P, P],
        "hash_digest": [P, P, S],
        "xof_init": [P], "xof_absorb": [P, P, S], "xof_finalize": [P],
        "xof_squeeze": [P, P, S],
        "fq_mat_vec_mul": [P, P, P, S, S],
        "rsdp_expand_matrix": [P, P], "rsdp_gen_secret_exp": [P, P],
        "mpc_expand_round": [P, P, P, P, C.c_uint16],
    }
    for name, types in signatures.items():
        fn = getattr(lib, name)
        fn.argtypes, fn.restype = types, None
    lib.fq_vec_inner.argtypes = [P, P, S]
    lib.fq_vec_inner.restype = C.c_uint8
    return lib


def buffer(data):
    return C.create_string_buffer(bytes(data), max(1, len(data)))


def ctx():
    # Opaque, suitably aligned storage accommodates both private context ABIs.
    return (C.c_uint64 * 512)()


def check_hash(lib, message, width):
    source, out, state = buffer(message), C.create_string_buffer(width), ctx()
    lib.hash_init(state)
    offset = 0
    for amount in (0, 1, 55, 64, 2, 127, len(message)):
        take = min(amount, len(message) - offset)
        lib.hash_update(state, C.byref(source, offset), take)
        offset += take
    lib.hash_final(state, out)
    result = out.raw
    lib.hash_digest(out, source, len(message))
    assert out.raw == result, "增量哈希与单次哈希不一致"
    lib.hash_final(state, out)
    return result, out.raw


def check_xof(lib, message, amounts):
    source, state = buffer(message), ctx()
    lib.xof_init(state)
    ignored = C.create_string_buffer(b"UNCHANGED")
    lib.xof_squeeze(state, ignored, 1)
    assert ignored.value == b"UNCHANGED", "finalize 前 squeeze 改写输出"
    for offset in range(0, len(message), 17):
        lib.xof_absorb(state, C.byref(source, offset), min(17, len(message) - offset))
    lib.xof_finalize(state)
    chunks = []
    for amount in amounts:
        out = C.create_string_buffer(max(1, amount))
        lib.xof_squeeze(state, out, amount)
        chunks.append(out.raw[:amount])
    return b"".join(chunks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--optimized", required=True)
    parser.add_argument("--level", type=int, choices=PARAMS, required=True)
    args = parser.parse_args()
    ref, opt = load(args.baseline), load(args.optimized)
    n, k, r, tau = PARAMS[args.level]
    width = args.level // 4
    rng = random.Random(20261204 + args.level)

    for length in (0, 1, 54, 55, 56, 57, 63, 64, 65, 119, 120, 127, 128, 129, 1024):
        message = rng.randbytes(length)
        assert check_hash(ref, message, width) == check_hash(opt, message, width), (
            "哈希差分失败", args.level, length)
        amounts = [0, 1, 2, 29, 31, 32, 33, 127, 128, 129, 4097]
        expected = check_xof(ref, message, amounts)
        assert check_xof(opt, message, amounts) == expected, ("XOF 分段差分失败", length)
        assert check_xof(opt, message, [sum(amounts)]) == expected, "XOF 分段语义改变"

    for cols in (0, 1, 15, 16, 17, 31, 32, 33, 76, 150, 221, 293, 512, 513):
        a, b = buffer(rng.randbytes(cols)), buffer(rng.randbytes(cols))
        assert ref.fq_vec_inner(a, b, cols) == opt.fq_vec_inner(a, b, cols), (
            "点积差分失败", cols)
        for rows in (0, 1, 3, 4, 5, 7, 8):
            matrix = buffer(rng.randbytes(rows * cols))
            outputs = [C.create_string_buffer(max(1, rows)) for _ in range(2)]
            for lib, out in zip((ref, opt), outputs):
                lib.fq_mat_vec_mul(out, matrix, b, rows, cols)
            assert outputs[0].raw == outputs[1].raw, ("矩阵差分失败", rows, cols)
        if cols:
            rows = 5
            # Preserve the reference's sequential semantics for overlapping output.
            for target in ("matrix", "vector"):
                matrices = [buffer(bytes(range(127)) * (rows * cols // 127 + 1))
                            for _ in range(2)]
                vectors = [buffer(bytes(range(127)) * (max(cols, rows) // 127 + 1))
                           for _ in range(2)]
                for i, lib in enumerate((ref, opt)):
                    out = matrices[i] if target == "matrix" else vectors[i]
                    lib.fq_mat_vec_mul(out, matrices[i], vectors[i], rows, cols)
                assert matrices[0].raw == matrices[1].raw, ("矩阵重叠差分失败", cols)
                assert vectors[0].raw == vectors[1].raw, ("向量重叠差分失败", cols)

    seed, salt = buffer(rng.randbytes(width)), buffer(rng.randbytes(width))
    for name, count in (("rsdp_expand_matrix", r * k), ("rsdp_gen_secret_exp", n)):
        outputs = [C.create_string_buffer(count) for _ in range(2)]
        for lib, out in zip((ref, opt), outputs):
            getattr(lib, name)(out, seed)
        assert outputs[0].raw == outputs[1].raw, ("采样差分失败", name)
    for dom in (2 * tau - 1, 3 * tau - 2):
        outputs = [(C.create_string_buffer(n), C.create_string_buffer(n)) for _ in range(2)]
        for lib, (eta, u) in zip((ref, opt), outputs):
            lib.mpc_expand_round(eta, u, seed, salt, dom)
        assert all(outputs[0][i].raw == outputs[1][i].raw for i in range(2)), (
            "轮展开差分失败", dom)
    print(f"QingLuan-{args.level}: 底层差分通过；完整 KAT 由父另行执行")


if __name__ == "__main__":
    main()
