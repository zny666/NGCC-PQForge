"""Separate native mutation children, with exact reference behavior comparison."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as CT
import json
from pathlib import Path
import sys
from next_pair import H, PY, libraries, paths, run, save, sha
from next_pike_verify import API, target
from next_pike_isolated_mutation_parity import serial


def workspace(name, side):
    return H / (name + "-isolated-mutations-" + side + "-01")


def probe(name, side, case, position):
    work = workspace(name, sys.argv[3])
    lib = libraries(name)[0] if side == "installed" else target(name, side)
    api = API(lib)
    seed = bytes((j * 7 + case * 19) & 255 for j in range(48))
    api.seed(seed)
    key = api.keygen(case % 16)
    enc = api.enc(key[0], (case + 3) % 16)
    assert enc[0] == 0
    corrupt = bytearray(enc[4])
    corrupt[position] ^= 128
    tag = f"{side}-{case}-{position}"
    save(work / (tag + ".input.json"), dict(
        case=case, position=position, seed=seed.hex(), pk=key[0].hex(),
        sk=key[1].hex(), corrupted_ct=bytes(corrupt).hex(),
        drng_before=enc[5].hex(), decapsulation_offset=1))
    CT.memmove(api.ctx, enc[5], 165)
    print("ISOLATED MUTATION BEGIN", name, side, case, position, flush=True)
    result = api.dec(key[1], bytes(corrupt), 1)
    save(work / (tag + ".output.json"), serial(result))


def main(name, side):
    assert name in ("pike2", "pike3")
    assert side in ("candidate", "current", "parent", "main")
    work = workspace(name, side)
    work.mkdir()
    normal = json.loads((paths(name)[2] / ("api-normal-" + side + ".json")).read_text())
    assert normal["status"] == "PASS"
    size = normal["sizes"]["ct"]
    positions = sorted({0, size // 2, size - 1})
    immutable = {str(p): sha(p) for p in (
        Path(__file__), H / "next_pike_verify.py", H / "next_pike_normal_replay.py",
        *map(Path, (libraries(name)[0], target(name, side))))}
    jobs = [(which, case, position) for case in range(30, 36)
            for position in positions for which in ("installed", side)]
    save(work / "plan.json", dict(name=name, side=side, jobs=jobs,
        immutable_inputs_sha256=immutable, native_limit=4, coordinator_threads=2))

    def execute(job):
        which, case, position = job
        run(work, f"{which}-{case}-{position}", [
            PY, "-B", H.parent / "run_four_native.py", PY, "-B",
            __file__, "probe", name, side, which, case, position], allowed=(0, 250))

    with ThreadPoolExecutor(max_workers=2) as executor:
        list(executor.map(execute, jobs))
    assert all(sha(p) == digest for p, digest in immutable.items())
    records = []
    for case in range(30, 36):
        for position in positions:
            tags = [f"{which}-{case}-{position}" for which in ("installed", side)]
            inputs = [json.loads((work / (tag + ".input.json")).read_text()) for tag in tags]
            exits = [json.loads((work / (tag + ".exit.json")).read_text())["exit"] for tag in tags]
            assert inputs[0] == inputs[1] and exits[0] == exits[1]
            if exits[0] == 0:
                outputs = [json.loads((work / (tag + ".output.json")).read_text()) for tag in tags]
                assert outputs[0] == outputs[1]
                outcome = "EXACT_RETURN_AND_DRNG_PARITY"
            else:
                assertions = [[line for line in (work / (tag + ".log")).read_text().splitlines()
                               if line.startswith("Assertion failed:")] for tag in tags]
                assert assertions[0] == assertions[1] and len(assertions[0]) == 1
                outcome = "EXACT_NATIVE_ASSERTION_PARITY"
            records.append(dict(case=case, position=position, exit=exits[0],
                                outcome=outcome, tags=tags))
    result = dict(status="PASS", meaning="MALFORMED_INPUT_BEHAVIOR_PARITY",
        name=name, side=side, mutation_pairs=len(records), native_processes=len(jobs),
        immutable_inputs_unchanged=True, libraries=normal["libraries"], records=records,
        limitations="Matching reference assertions are observable. This establishes behavior parity for these inputs, not malformed-input rejection or robustness.")
    save(work / "result.json", result)
    save(work / "manifest.json", {str(p.relative_to(work)): sha(p) for p in work.rglob("*")
         if p.is_file() and p.name != "manifest.json"})
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "probe":
        _, name, _, which, case, position = sys.argv[1:]
        probe(name, which, int(case), int(position))
    else:
        main(*sys.argv[2:])
