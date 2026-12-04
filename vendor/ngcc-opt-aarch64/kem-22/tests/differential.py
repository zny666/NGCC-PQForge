#!/usr/bin/env python3
"""Parent-only validation entry: no timing, exact reference byte comparison.

--build DIR explicitly compiles standalone reference/optimized libraries.
Without --build, --reference-dir and --optimized-dir use existing libraries.
No requirement that original decapsulation equals encapsulation is imposed.
"""
import argparse
import ctypes as C
import json
import os
from pathlib import Path
import platform
import random
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
OPT = HERE.parent
ROOT = OPT.parents[2]
REF = ROOT / "vendor/ngcc/kem-22/Implementations/Reference_Implementation"
LABELS = ("Mithril-128", "Mithril-256", "Mithril-512")
U16 = C.c_uint16
U64 = C.c_ulonglong
PTR = C.c_void_p
POLY = U16 * 128


def build(directory):
    if platform.machine().lower() not in ("aarch64", "arm64"):
        raise RuntimeError("native AArch64 host required")
    config = json.loads((OPT / "implementation.json").read_text())
    sources = ("arith/poly.c", "arith/ring.c", "arith/packing.c",
               "arith/uniform.c", "pke.c", "kem.c",
               "utils/auxfunc.c", "utils/drng.c")
    for kind in ("reference", "optimized"):
        dest = directory / kind
        dest.mkdir(parents=True, exist_ok=True)
        for label in LABELS:
            ref = REF / label
            entry = config["overrides"][label] if kind == "optimized" else {}
            selected = []
            for source in sources:
                replacements = [value for suffix, value in
                                entry.get("replace", {}).items()
                                if source.endswith(suffix)]
                if len(replacements) > 1:
                    raise RuntimeError(f"ambiguous replacement: {source}")
                selected.append(OPT / replacements[0] if replacements else ref / source)
            if kind == "optimized":
                selected.extend(OPT / name for name in config["assembly"])
                selected.extend(OPT / name for name in entry.get("add", []))
            selected.append(HERE / "validation_globals.c")
            command = shlex.split(os.environ.get("CC", "clang"))
            command += ["-O2", "-fPIC", "-std=gnu11", "-fwrapv",
                        "-fno-strict-aliasing", "-march=armv8.4-a+crypto+sha3",
                        f"-DRRLWR_SECURITY_LEVEL={label.split('-')[1]}",
                        f"-I{ref}", f"-I{ref / 'arith'}", f"-I{ref / 'utils'}",
                        f"-I{OPT}"]
            command += [f"-I{OPT / name}" for name in entry.get("include_dirs", [])]
            command += ["-D" + value for value in entry.get("defines", [])]
            command += ["-dynamiclib" if platform.system() == "Darwin" else "-shared"]
            command += [str(path) for path in selected]
            command += ["-o", str(dest / f"lib{label}.so")]
            print("BUILD", shlex.join(command), flush=True)
            subprocess.run(command, check=True)
    return directory / "reference", directory / "optimized"


def bytebuf(data):
    return (C.c_ubyte * len(data)).from_buffer_copy(data)


def random_poly(rng, mask=65535):
    return POLY(*(rng.getrandbits(16) & mask for _ in range(128)))


def configure(lib):
    for name in ("poly_mul_toom4", "poly_mul_toom4_u16", "poly_macc_toom4_u16",
                 "poly_mul_schoolbook", "poly_add", "poly_sub"):
        function = getattr(lib, name)
        function.argtypes = [PTR, PTR, PTR]
        function.restype = None
    for name, args in {
        "ring_to_Awin": [PTR, PTR],
        "ring_mul_Awin": [PTR, PTR, PTR, C.c_int],
        "ring_mul_Awin_round_p": [PTR, PTR, PTR, C.c_int],
        "ring_mul_Awin_add_msg_pack_t": [PTR, PTR, PTR, PTR],
        "pke_keygen": [PTR] * 4,
        "pke_encrypt": [PTR] * 4,
        "pke_decrypt": [PTR] * 3,
        "init_random_number": [PTR, PTR, U64],
        "kem_keygen": [PTR, PTR, PTR, PTR],
        "kem_enc": [PTR, U64, PTR, PTR, PTR, PTR],
        "kem_dec": [PTR, U64, PTR, U64, PTR, PTR],
    }.items():
        function = getattr(lib, name)
        function.argtypes = args
        function.restype = C.c_int if name.startswith(("pke_", "kem_", "init_")) else None
    for name in ("pk", "sk", "ss", "ct"):
        function = getattr(lib, f"kem_get_{name}_len_bytes")
        function.argtypes = []
        function.restype = U64


def same(tag, left, right):
    if left != right:
        raise AssertionError(f"{tag}: reference/optimized mismatch")


def check_leaf(lib, rng):
    kernel = lib.pqf_mithril_mul32
    kernel.argtypes = [PTR, PTR, PTR]
    kernel.restype = None
    cases = [(0, 0), (65535, 65535), (32768, 65535), (1, 65535)]
    inputs = [([a] * 32, [b] * 32) for a, b in cases]
    inputs += [([rng.getrandbits(16) for _ in range(32)],
                [rng.getrandbits(16) for _ in range(32)]) for _ in range(128)]
    for a, b in inputs:
        expected = [0] * 64
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                expected[i + j] = (expected[i + j] + x * y) & 65535
        # Offset all buffers by two bytes to exercise non-16-byte alignment.
        aa = (U16 * 34)(0x1234, *a, 0x5678)
        bb = (U16 * 34)(0x1234, *b, 0x5678)
        out = (U16 * 66)(*([0xdead] * 66))
        kernel(C.byref(aa, 2), C.byref(bb, 2), C.byref(out, 2))
        same("leaf convolution", list(out)[1:65], expected)
        same("leaf guards", (out[0], out[65]), (0xdead, 0xdead))
        same("leaf input a", list(aa), [0x1234, *a, 0x5678])
        same("leaf input b", list(bb), [0x1234, *b, 0x5678])


def check_poly(ref, opt, rng, iterations):
    cases = [(POLY(), POLY()),
             (POLY(*([65535] * 128)), POLY(*([65535] * 128))),
             (POLY(*(65535 if i & 1 else 32768 for i in range(128))),
              POLY(*(8191 if i & 1 else 8192 for i in range(128))))]
    for mask in (65535, 8191, 2047, 3):
        cases += [(random_poly(rng, mask), random_poly(rng, mask))
                  for _ in range(iterations)]
    for f, g in cases:
        saved = (bytes(f), bytes(g))
        for name in ("poly_mul_toom4", "poly_mul_toom4_u16", "poly_macc_toom4_u16"):
            initial = random_poly(rng)
            left = POLY.from_buffer_copy(initial)
            right = POLY.from_buffer_copy(initial)
            getattr(ref, name)(left, f, g)
            getattr(opt, name)(right, f, g)
            same(name, bytes(left), bytes(right))
            same("poly input preservation", (bytes(f), bytes(g)), saved)
        # poly_mul_toom4 uses a temporary and supports output/input aliases.
        for alias in (0, 1):
            left = [POLY.from_buffer_copy(f), POLY.from_buffer_copy(g)]
            right = [POLY.from_buffer_copy(f), POLY.from_buffer_copy(g)]
            ref.poly_mul_toom4(left[alias], *left)
            opt.poly_mul_toom4(right[alias], *right)
            same("poly alias", bytes(left[alias]), bytes(right[alias]))
    # Do not replace the reference Toom result by a schoolbook oracle:
    # full-width interpolation semantics must match the submitted C exactly.


def check_ring(ref, opt, rng, k, ell, logt, iterations):
    for _ in range(iterations):
        a = (U16 * (128 * k))(*(rng.getrandbits(16) for _ in range(128 * k)))
        b = (U16 * (128 * k))(*(rng.getrandbits(16) for _ in range(128 * k)))
        windows = [(U16 * (128 * (2 * k - 1)))() for _ in range(2)]
        for lib, window in zip((ref, opt), windows):
            lib.ring_to_Awin(window, a)
        same("Awin", bytes(windows[0]), bytes(windows[1]))
        for rows in sorted({1, ell, k}):
            for name in ("ring_mul_Awin", "ring_mul_Awin_round_p"):
                outputs = [(U16 * (128 * rows))() for _ in range(2)]
                for lib, output, window in zip((ref, opt), outputs, windows):
                    getattr(lib, name)(output, window, b, rows)
                same(name, bytes(outputs[0]), bytes(outputs[1]))
        msg = bytebuf(rng.randbytes(ell * 16))
        outputs = [(C.c_ubyte * (ell * logt * 16))() for _ in range(2)]
        for lib, output, window in zip((ref, opt), outputs, windows):
            lib.ring_mul_Awin_add_msg_pack_t(output, window, b, msg)
        same("ring message packing", bytes(outputs[0]), bytes(outputs[1]))


def check_api(ref, opt, rng, k, ell, logt, iterations):
    sizes = {name: getattr(ref, f"kem_get_{name}_len_bytes")()
             for name in ("pk", "sk", "ss", "ct")}
    same("API lengths", sizes,
         {name: getattr(opt, f"kem_get_{name}_len_bytes")() for name in sizes})
    for _ in range(iterations):
        seed_a, seed_s, seed_sp = [bytebuf(rng.randbytes(64)) for _ in range(3)]
        message = bytebuf(rng.randbytes(ell * 16))
        pke = []
        for lib in (ref, opt):
            pk = (C.c_ubyte * sizes["pk"])()
            sk = (C.c_ubyte * (32 * k))()
            ct = (C.c_ubyte * sizes["ct"])()
            decoded = (C.c_ubyte * (16 * ell))()
            codes = (lib.pke_keygen(pk, sk, seed_a, seed_s),
                     lib.pke_encrypt(ct, pk, message, seed_sp),
                     lib.pke_decrypt(decoded, ct, sk))
            pke.append((codes, bytes(pk), bytes(sk), bytes(ct), bytes(decoded)))
        same("PKE deterministic transcript", pke[0], pke[1])
        seed = bytebuf(rng.randbytes(55))
        transcripts = []
        for lib in (ref, opt):
            state = (C.c_ubyte * 165).in_dll(lib, "drng_algorithm")
            status = lib.init_random_number(state, seed, 55)
            pk, sk, ss, ct = [(C.c_ubyte * sizes[name])()
                              for name in ("pk", "sk", "ss", "ct")]
            plen, slen, sslen, ctlen = U64(), U64(), U64(), U64()
            kg = lib.kem_keygen(pk, C.byref(plen), sk, C.byref(slen))
            enc = lib.kem_enc(pk, plen.value, ss, C.byref(sslen), ct, C.byref(ctlen))
            decodes = []
            for corrupt in (False, True):
                candidate = bytebuf(bytes(ct))
                if corrupt:
                    candidate[len(candidate) // 2] ^= 1
                decoded = (C.c_ubyte * sizes["ss"])()
                length = U64()
                code = lib.kem_dec(sk, slen.value, candidate, ctlen.value,
                                   decoded, C.byref(length))
                decodes.append((code, length.value, bytes(decoded)))
            bad_output = (C.c_ubyte * sizes["ss"])(*([0xa5] * sizes["ss"]))
            bad_length = U64(0x1234)
            bad = lib.kem_dec(sk, slen.value - 1, ct, ctlen.value,
                              bad_output, C.byref(bad_length))
            transcripts.append((status, kg, enc, plen.value, slen.value,
                                sslen.value, ctlen.value, bytes(pk), bytes(sk),
                                bytes(ss), bytes(ct), decodes, bad,
                                bad_length.value, bytes(bad_output), bytes(state)))
        same("KEM transcript, valid/tampered/invalid-length", *transcripts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, help="explicit parent-only build directory")
    parser.add_argument("--reference-dir", type=Path)
    parser.add_argument("--optimized-dir", type=Path)
    parser.add_argument("--iterations", type=int, default=16)
    args = parser.parse_args()
    if args.iterations < 1:
        parser.error("--iterations must be positive")
    if args.build:
        reference, optimized = build(args.build.resolve())
    elif args.reference_dir and args.optimized_dir:
        reference, optimized = args.reference_dir, args.optimized_dir
    else:
        parser.error("use --build or both prebuilt library directories")
    for label in LABELS:
        ref = C.CDLL(str((reference / f"lib{label}.so").resolve()), mode=C.RTLD_LOCAL)
        opt = C.CDLL(str((optimized / f"lib{label}.so").resolve()), mode=C.RTLD_LOCAL)
        configure(ref)
        configure(opt)
        # Parameter-local headers differ: Mithril-256 actually packs LOGT=4.
        # Derive dimensions from this module's public sizes before allocating.
        pk_size = ref.kem_get_pk_len_bytes()
        ss_size = ref.kem_get_ss_len_bytes()
        ct_size = ref.kem_get_ct_len_bytes()
        assert (pk_size - 64) % 176 == 0 and ss_size % 16 == 0
        k, ell = (pk_size - 64) // 176, ss_size // 16
        assert k > 0 and ell > 0 and (ct_size - 176 * k) % (16 * ell) == 0
        logt = (ct_size - 176 * k) // (16 * ell)
        assert logt in (3, 4, 8), (label, logt)
        rng = random.Random(0x220000 + k)
        check_leaf(opt, rng)
        check_poly(ref, opt, rng, args.iterations)
        check_ring(ref, opt, rng, k, ell, logt, args.iterations)
        check_api(ref, opt, rng, k, ell, logt, args.iterations)
        print(f"PASS {label}: leaf/poly/ring/PKE/KEM exact differential", flush=True)


if __name__ == "__main__":
    main()
