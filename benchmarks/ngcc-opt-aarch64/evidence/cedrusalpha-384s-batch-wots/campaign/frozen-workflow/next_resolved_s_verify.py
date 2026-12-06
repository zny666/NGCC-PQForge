"""Full-module fields/pages and exact uninterrupted signature replay."""
import ctypes as CT
import json
import re
import sys
from next_pair import H, R, PY, paths, libraries, run, save, sha
sys.path.insert(0, str(H.parent / "breadth-r06"))
from parent_signature_api import API, Buffer, checksum


def target(name, side):
    identity, parameter, lane = paths(name)
    if side == "installed":
        return libraries(name)[0]
    return lane / side / "build/modules" / identity / "lib" / f"lib{parameter}.so"


def support_gate(lane):
    preserved = json.loads((lane / "source-preservation.json").read_text())
    assert preserved["verifier_sha256"] == sha(__file__)
    from pathlib import Path
    for path, digest in preserved["helper_sha256"].items():
        assert sha(path) == sha(lane / Path(path).name) == digest


def components(name, side):
    _, parameter, lane = paths(name)
    support_gate(lane)
    tests = lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-21/tests"
    lib = target(name, side)
    run(lane, "field-" + side, [PY, "-B", H.parent / "run_four_native.py",
        PY, "-B", tests / "math_oracle.py", "--bridge", lane / "field-bridge.dylib",
        "--module", lib])
    text = (lane / ("field-" + side + ".log")).read_text()
    match = re.fullmatch(
        r"PASS integer GF oracle, alias/canary, header ABI: (\d+) cases\s*", text)
    assert match and int(match[1]) > 90000
    run(lane, "page-" + side, [lane / "page-abi", lib, name[8:-1]])
    assert "PASS guard pages, exact-width loads/stores, alias, integer API AAPCS64" in (
        lane / ("page-" + side + ".log")).read_text()
    save(lane / ("component-" + side + ".json"), dict(
        status="PASS", parameter=parameter, integer_checks=int(match[1]),
        library=dict(path=str(lib), sha256=sha(lib)),
        field_log_sha256=sha(lane / ("field-" + side + ".log")),
        page_log_sha256=sha(lane / ("page-" + side + ".log")),
        bridge_sha256=sha(lane / "field-bridge.dylib"),
        page_harness_sha256=sha(lane / "page-abi"),
        scope="All nine fields, exhaustive GF64/160/256 monomials, randomized narrow operands, aliases and canaries; exact packed pages, protocol pages and integer API AAPCS64 with negative controls.",
        sanitizer_claim=False))


def verify(name, side, bound):
    assert name in ("resolved160s", "resolved256s")
    _, parameter, lane = paths(name)
    support_gate(lane)
    apis = [API(str(p)) for p in (libraries(name)[0], target(name, side))]
    assert apis[0].sizes == apis[1].sizes
    paired, cross, mutations = 0, 0, 0
    formal_records, checksums = [], []
    for case in range(36):
        seed = (bytes((j + (case >> ((j % 8) * 8))) & 255 for j in range(48))
                if case < 30 else bytes((j * 7 + case * 19) & 255 for j in range(48)))
        message = (bytes(range(56)) if case < 30 else bytes(
            (i * 19 + case) & 255 for i in range((0, 1, 15, 65, 257, 4113)[case - 30])))
        for api in apis:
            api.seed(seed)
        keys = [api.keygen(case % 16) for api in apis]
        assert keys[0] == keys[1]
        signed = [api.sign(key[1], message, (case + 3) % 16)
                  for api, key in zip(apis, keys)]
        assert signed[0] == signed[1]
        assert signed[0][:2] == (0, apis[0].sizes["sig"])
        verified = [api.verify(key[0], sig[2], message, (case + 7) % 16)
                    for api, key, sig in zip(apis, keys, signed)]
        assert verified[0] == verified[1] and verified[0][0] == 0
        paired += 3
        if case < 30:
            fingerprint = checksum((keys[0][0], message, signed[0][2], b""))
            checksums.append(fingerprint)
            formal_records.append(dict(
                seed=seed.hex(), pk=keys[0][0].hex(), sk=keys[0][1].hex(),
                signature=signed[0][2].hex(), message=message.hex(),
                keygen_drng=keys[0][2].hex(), sign_drng=signed[0][3].hex(),
                verify_drng=verified[0][1].hex(),
                keygen_probe=[x.hex() for x in keys[0][3]],
                sign_probe=[x.hex() for x in signed[0][4]],
                verify_probe=[x.hex() for x in verified[0][2]],
                public_case_fnv1a64=fingerprint))
        else:
            for i, api in enumerate(apis):
                assert api.verify(keys[1-i][0], signed[1-i][2], message, 15) == verified[i]
                cross += 1
            for position in sorted({0, len(signed[0][2]) // 2, len(signed[0][2]) - 1}):
                corrupt = bytearray(signed[0][2])
                corrupt[position] ^= 128
                observed = [api.verify(keys[0][0], bytes(corrupt), message, 1)
                            for api in apis]
                assert observed[0] == observed[1] and observed[0][0] != 0
                mutations += 1
                paired += 1
            altered = bytes([message[0] ^ 128]) + message[1:] if message else b"\x80"
            observed = [api.verify(keys[0][0], signed[0][2], altered, 7) for api in apis]
            assert observed[0] == observed[1] and observed[0][0] != 0
            paired += 1
            for kind, claim in (
                ("sk", 0), ("sk", len(keys[0][1]) - 1),
                ("pk", 0), ("pk", len(keys[0][0]) - 1),
                ("sig", 0), ("sig", len(signed[0][2]) - 1),
            ):
                observed = []
                for api in apis:
                    CT.memmove(api.ctx, signed[0][3], 165)
                    observed.append(api.sign(keys[0][1], message, 7, claim)
                        if kind == "sk" else api.verify(keys[0][0], signed[0][2], message, 7,
                            pk_claim=claim if kind == "pk" else None,
                            sig_claim=claim if kind == "sig" else None))
                assert observed[0] == observed[1] and observed[0][0] != 0
                paired += 1
    raw = {}
    if bound:
        for measured_side in ("installed", "candidate", "current"):
            for batch in range(3):
                path = lane / (f"incremental-current-{batch}.json"
                    if measured_side == "current" else f"formal-{measured_side}-{batch}.json")
                data = json.loads(path.read_text())
                assert data["samples"] == 30 and data["public_case_fnv1a64"] == checksums
                raw[str(path)] = sha(path)
        assert len(raw) == 9
    component = json.loads((lane / ("component-" + side + ".json")).read_text())
    assert component["status"] == "PASS"
    assert component["library"]["sha256"] == sha(target(name, side))
    save(lane / ("api-" + side + ("-bound" if bound else "") + ".json"), dict(
        status="PASS", parameter=parameter, paired_exact_checks=paired,
        cross_verifications=cross, mutation_rejection_checks=mutations,
        integer_checks=component["integer_checks"], formal_full_records_per_side=30,
        independent_seed_cases=6, formal_full_records=formal_records, sizes=apis[0].sizes,
        all90_checksums_per_side_reconstructed=bound, raw_sha256=raw,
        libraries=[dict(path=api.path, sha256=sha(api.path)) for api in apis],
        scope="Exact full pk/sk/signature, lengths/returns, uninterrupted DRNG165 and cloned probes; offsets 0..15, immutable inputs, sentinels, crossed verification, message/signature rejection and malformed claim parity.",
        limitations="Bounded checks; no sanitizer or official-vector claim, NULL or physically short allocation testing."))
    print(json.dumps(dict(name=name, side=side, status="PASS", paired=paired,
        cross=cross, integer=component["integer_checks"])), flush=True)


def check(name, side="candidate", bound=True):
    _, _, lane = paths(name)
    if not (lane / ("abi-" + side + ".exit.json")).exists():
        run(lane, "abi-" + side, [PY, "-B", __file__, "components", name, side])
    run(lane, "api-" + side + ("-bound" if bound else ""), [
        PY, "-B", H.parent / "run_four_native.py", PY, "-B", __file__,
        "verify", name, side, str(int(bound))])


def prepare(name):
    _, parameter, lane = paths(name)
    tests = lane / "candidate/project/vendor/ngcc-opt-aarch64/sign-21/tests"
    headers = lane / "installed/project/vendor/ngcc/sign-21/Implementations/Reference_Implementation" / parameter
    run(lane, "field-bridge-compile", ["clang", "-O2", "-std=gnu11",
        "-I" + str(headers), "-dynamiclib", tests / "field_bridge.c",
        "-o", lane / "field-bridge.dylib"])
    run(lane, "page-abi-compile", ["clang", "-O2", "-std=gnu11",
        "-I" + str(headers), tests / "page_abi.c", tests / "abi_probe.S",
        "-o", lane / "page-abi"])
    api = lane / "installed/project/vendor/ngcc/api"
    run(lane, "kat-compile", ["clang", "-O2", "-std=gnu11", "-I" + str(api),
        api / "ngcc_kat.c", api / "drng.c", "-o", lane / "ngcc_kat"])
    for side, lib in zip(("installed", "candidate"), libraries(name)):
        folder = lane / ("kat-" + side)
        folder.mkdir()
        run(lane, "kat-" + side, [lane / "ngcc_kat", "--out-dir", folder,
            "--count", "100", "--timeout", "0", lib], allowed=(0, 2))
    a, b = [list((lane / ("kat-" + side)).glob("KAT_*.txt"))
            for side in ("installed", "candidate")]
    assert len(a) == len(b) == 1 and a[0].name == b[0].name
    assert a[0].read_bytes() == b[0].read_bytes()
    assert a[0].read_text().count("Count = ") == 100
    save(lane / "kat-parity.json", dict(status="PASS", records_per_side=100,
        full_file_equal=True, sha256=sha(a[0]), official_vectors_checked=False))
    components(name, "installed")
    check(name, bound=False)


if __name__ == "__main__":
    action, name, *rest = sys.argv[1:]
    if action == "components":
        components(name, rest[0])
    elif action == "verify":
        verify(name, rest[0], bool(int(rest[1])))
    elif action == "prepare":
        prepare(name)
    else:
        raise ValueError(action)
