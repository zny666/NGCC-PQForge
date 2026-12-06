"""Draft full-module signature, integer field, ABI and raw-fingerprint checks."""
import ctypes as CT
import json
from pathlib import Path
import random
import re
import sys
from next_pair import H, R, budget, save, sha
from next_guarded_region import EndRegion

sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import API, checksum


def field_check(parameter, target, abi_path):
    profile = parameter.removeprefix("SQISign2Dsquare-Level").split("_")[0]
    origin = R / "vendor/ngcc/sign-25/Implementations/Reference_Implementation" / (
        "SQISign2Dsquare-Level" + profile)
    header = origin / "ec_arithmetic/include/fp_constants.h"
    n = int(re.search(r"#define NWORDS_FIELD (\d+)", header.read_text())[1])
    fields = list((origin / "ec_arithmetic").glob("fp_p[0-9]*.c"))
    assert len(fields) == 1
    p = int(re.search(r"/\* m = (0x[0-9a-fA-F]+)", fields[0].read_text())[1], 16)
    assert p % 4 == 3
    exported_p = sum(int(v) << (64 * i) for i, v in enumerate(
        (CT.c_uint64 * n).in_dll(target.lib, "p")))
    assert exported_p == p
    radix = pow(2, 64 * n, p)
    rng = random.Random(0x534651 + int(profile[0]))
    values = [0, 1, 2, 3, p - 1, p - 2, (p - 1) // 2, (p + 1) // 2]
    values += [rng.randrange(p) for _ in range(16)]
    for symbol in ("fp_inv", "fp_sqrt"):
        fn = getattr(target.lib, symbol)
        fn.argtypes, fn.restype = [CT.c_void_p], None
    target.lib.fp_is_square.argtypes = [CT.c_void_p]
    target.lib.fp_is_square.restype = CT.c_uint32
    target.lib.fp_half.argtypes = [CT.c_void_p, CT.c_void_p]
    target.lib.fp_half.restype = None
    records = []
    for case, value in enumerate(values):
        encoded = (value * radix % p).to_bytes(n * 8, "little")
        for op in ("inv", "square", "sqrt", "half"):
            if op == "inv":
                expected = pow(value, p - 2, p)
            elif op == "square":
                expected = 0xFFFFFFFF if pow(value, (p - 1) // 2, p) == 1 else 0
            elif op == "sqrt":
                expected = pow(value, (p + 1) // 4, p)
                if expected & 1:
                    expected = p - expected
            else:
                expected = value * ((p + 1) // 2) % p
            if op != "square":
                expected = (expected * radix % p).to_bytes(n * 8, "little")
            for alias in ("separate", "in-place"):
                source = EndRegion(encoded)
                out = source if alias == "in-place" else EndRegion(b"\xA5" * (n * 8))
                try:
                    if op == "square":
                        observed = target.lib.fp_is_square(source.pointer)
                        assert source.bytes() == encoded
                    elif op == "half":
                        target.lib.fp_half(out.pointer, source.pointer)
                        observed = out.bytes()
                    else:
                        if out is not source:
                            CT.memmove(out.pointer, source.pointer, n * 8)
                        getattr(target.lib, "fp_" + op)(out.pointer)
                        observed = out.bytes()
                    if out is not source:
                        assert source.bytes() == encoded
                    assert observed == expected, (parameter, op, case, alias)
                    records.append(dict(op=op, case=case, alias=alias,
                        output=observed.hex() if isinstance(observed, bytes) else observed))
                finally:
                    if out is not source:
                        out.close()
                    source.close()
    abi = CT.CDLL(str(abi_path)).pqf_check_abi
    abi.argtypes, abi.restype = [CT.c_void_p] * 9, CT.c_int
    abi_ops = []
    for op in ("inv", "sqrt", "is_square", "half"):
        source = EndRegion((7 * radix % p).to_bytes(n * 8, "little"))
        out = EndRegion(b"\xA5" * (n * 8))
        try:
            args = [out.pointer, source.pointer] if op == "half" else [source.pointer]
            assert abi(getattr(target.lib, "fp_" + op), *args,
                       *([None] * (8 - len(args)))) == 0
            abi_ops.append(op)
        finally:
            out.close()
            source.close()
    assert len(records) == 192
    return dict(integer_checks=192, scalar_inputs=24, records=records,
        end_page_guarded=True, abi_entries=abi_ops, modulus=hex(p),
        source_sha256={str(path): sha(path) for path in (
            fields[0], header, origin / "fp.c", origin / "tutil.h")},
        library=dict(path=str(target.path), sha256=sha(target.path)))


def verify(parameter, reference_path, target_path, abi_path, output, raw_paths):
    assert parameter.startswith("SQISign2Dsquare-Level")
    descriptor = json.loads((R / "vendor/ngcc-opt-aarch64/sign-25/implementation.json").read_text())
    assert parameter in descriptor["parameters"]
    assert not output.exists()
    with budget.slot():
        apis = [API(str(path)) for path in (reference_path, target_path)]
        assert apis[0].sizes == apis[1].sizes
        components = [field_check(parameter, api, abi_path) for api in apis]
        assert components[0]["records"] == components[1]["records"]
        formal, fingerprints = [], []
        paired, crossed, rejected, mutations, malformed = 0, 0, 0, 0, 0
        for case in range(36):
            seed = (bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
                    if case < 30 else bytes((j * 7 + case * 19) & 255 for j in range(48)))
            length = 56 if case < 30 else (0, 1, 15, 64, 255, 1024)[case - 30]
            message = (bytes(range(56)) if case < 30 else
                       bytes((j * 13 + case) & 255 for j in range(length)))
            for api in apis:
                api.seed(seed)
            keys = [api.keygen(case % 16) for api in apis]
            assert keys[0] == keys[1]
            signed = [api.sign(key[1], message, (case + 3) % 16)
                      for api, key in zip(apis, keys)]
            assert signed[0] == signed[1]
            assert signed[0][0] == 0 and signed[0][1] == apis[0].sizes["sig"]
            verified = [api.verify(key[0], signature[2], message, (case + 7) % 16)
                        for api, key, signature in zip(apis, keys, signed)]
            assert verified[0] == verified[1] and verified[0][0] == 0
            paired += 3
            for i, api in enumerate(apis):
                assert api.verify(keys[1-i][0], signed[1-i][2], message, 15) == verified[i]
                crossed += 1
            if case < 30:
                changed = bytes([message[0] ^ 128]) + message[1:]
                failures = [api.verify(key[0], signature[2], changed, 1)
                            for api, key, signature in zip(apis, keys, signed)]
                assert failures[0] == failures[1] and failures[0][0] != 0
                rejected += 1
                fingerprint = checksum((keys[0][0], changed, signed[0][2], b""))
                fingerprints.append(fingerprint)
                formal.append(dict(seed=seed.hex(), message=message.hex(),
                    altered_message=changed.hex(), pk=keys[0][0].hex(),
                    sk=keys[0][1].hex(), signature=signed[0][2].hex(),
                    keygen_drng=keys[0][2].hex(), sign_drng=signed[0][3].hex(),
                    verify_drng=verified[0][1].hex(),
                    post_verify_probe=verified[0][2][0].hex(),
                    post_verify_probe_state=verified[0][2][1].hex(),
                    altered_message_return=failures[0][0],
                    public_case_fnv1a64=fingerprint))
            else:
                for position in sorted({0, len(signed[0][2]) // 2, len(signed[0][2]) - 1}):
                    changed = bytearray(signed[0][2])
                    changed[position] ^= 128
                    responses = [api.verify(key[0], bytes(changed), message, 1)
                                 for api, key in zip(apis, keys)]
                    assert responses[0] == responses[1]
                    mutations += 1
                for pk_claim, sig_claim in ((0, apis[0].sizes["sig"]),
                    (apis[0].sizes["pk"] - 1, apis[0].sizes["sig"]),
                    (apis[0].sizes["pk"], 0),
                    (apis[0].sizes["pk"], apis[0].sizes["sig"] - 1)):
                    responses = [api.verify(key[0], signature[2], message, 7,
                                           pk_claim, sig_claim)
                                 for api, key, signature in zip(apis, keys, signed)]
                    assert responses[0] == responses[1] and responses[0][0] != 0
                    malformed += 1
        bound = {}
        for path in raw_paths:
            data = json.loads(path.read_text())
            assert data["id"] == "sign-25" and data["instance"] == parameter
            assert data["complete"] is True and data["validation"] == "pass"
            assert data["samples"] == 30 and data["worker_threads"] == 1
            assert data["seed_schedule"] == "original-48-byte-sample-index-v1"
            assert data["message_bytes"] == 56
            assert data["public_case_fnv1a64"] == fingerprints
            bound[str(path)] = sha(path)
        assert not raw_paths or len(bound) == 9
    save(output, dict(status="PASS", parameter=parameter, integer_checks=192,
        component_checks=components, paired_exact_checks=paired,
        cross_verifications=crossed, altered_message_rejections=rejected,
        signature_mutation_parity_checks=mutations,
        malformed_length_rejections=malformed, formal_full_records_per_side=30,
        independent_seed_cases=6, formal_full_records=formal,
        all90_checksums_per_side_reconstructed=bool(raw_paths), raw_sha256=bound,
        sizes=apis[0].sizes, libraries=[dict(path=str(api.path), sha256=sha(api.path))
                                      for api in apis],
        coordinator_sha256=sha(__file__), abi_library_sha256=sha(abi_path),
        guarded_allocator_sha256=sha(H / "next_guarded_region.py"),
        api_wrapper_sha256=sha(H.parent / "breadth-r06/parent_signature_api.py"),
        scope="Full exact keys/signatures, returns/lengths, uninterrupted DRNG and cloned probes; offsets/sentinels, immutable inputs, cross-verification, mutation parity and malformed lengths; actual full-module integer field and ABI checks.",
        limitations="Bounded native checks; generated KAT and timing acceptance are separate gates."))
    print("SQISQUARE FULL MODULE VERIFY PASS", parameter, 192, len(bound), flush=True)


if __name__ == "__main__":
    assert len(sys.argv) in (6, 15)
    verify(sys.argv[1], *(Path(value) for value in sys.argv[2:6]),
           [Path(value) for value in sys.argv[6:]])
