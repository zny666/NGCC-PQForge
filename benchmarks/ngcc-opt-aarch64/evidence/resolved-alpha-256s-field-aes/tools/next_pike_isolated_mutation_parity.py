"""Compare malformed-ciphertext behavior in independent budgeted processes."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as CT
import json
from pathlib import Path
import sys

from next_pair import H, PY, libraries, paths, run, save, sha

WORK = H / "pike-isolated-mutation-parity-01"
ASSERTION = ("Assertion failed: (is_point_equal(PnQ, P)), function point_ratio, "
             "file biextension.c, line 185.")


def serial(value):
    if isinstance(value, bytes):
        return dict(bytes=len(value), hex=value.hex())
    if isinstance(value, (tuple, list)):
        return [serial(part) for part in value]
    return value


def probe(side, case, position):
    from next_pike_verify import API
    lib = libraries("pike2")[0 if side == "installed" else 1]
    api = API(lib)
    seed = bytes((j * 7 + case * 19) & 255 for j in range(48))
    api.seed(seed)
    keys = api.keygen(case % 16)
    encaps = api.enc(keys[0], (case + 3) % 16)
    assert encaps[0] == 0 and len(encaps[4]) == 882
    before = encaps[5]
    corrupted = bytearray(encaps[4])
    corrupted[position] ^= 128
    tag = f"{side}-{case}-{position}"
    inputs = dict(case=case, position=position, seed=seed.hex(),
                  pk=keys[0].hex(), sk=keys[1].hex(),
                  corrupted_ct=bytes(corrupted).hex(), drng_before=before.hex(),
                  decapsulation_offset=1)
    save(WORK / (tag + ".input.json"), inputs)
    CT.memmove(api.ctx, before, 165)
    print("ISOLATED MUTATION BEGIN", side, case, position, flush=True)
    observed = api.dec(keys[1], bytes(corrupted), 1)
    save(WORK / (tag + ".output.json"), serial(observed))
    print("ISOLATED MUTATION RETURNED", side, case, position, flush=True)


def main():
    WORK.mkdir()
    _, _, lane = paths("pike2")
    assert json.loads((lane / "api-candidate.exit.json").read_text())["exit"] == 250
    immutable = {str(path): sha(path) for path in (
        H / "next_pike_verify.py", H / "next_pike_support.py",
        lane / "verification-support.json", *map(Path, libraries("pike2")))}
    # The observed completed trace established this ciphertext size.
    positions = (0, 882 // 2, 882 - 1)
    jobs = [(side, case, position) for case in range(30, 36)
            for position in positions for side in ("installed", "candidate")]
    save(WORK / "plan.json", dict(
        immutable_inputs_sha256=immutable, jobs=jobs, native_limit=4,
        coordinator_threads=2, reproduction_only=True,
        original_workflow_unchanged=True, publication_commands=False))

    def execute(job):
        side, case, position = job
        tag = f"{side}-{case}-{position}"
        run(WORK, tag, [PY, "-B", H.parent / "run_four_native.py",
                       PY, "-B", __file__, "probe", side, str(case),
                       str(position)], allowed=(0, 250))
        return tag

    with ThreadPoolExecutor(max_workers=2) as executor:
        list(executor.map(execute, jobs))
    assert all(sha(path) == digest for path, digest in immutable.items())
    records = []
    for case in range(30, 36):
        for position in positions:
            tags = [f"{side}-{case}-{position}"
                    for side in ("installed", "candidate")]
            inputs = [json.loads((WORK / (tag + ".input.json")).read_text())
                      for tag in tags]
            assert inputs[0] == inputs[1], (case, position, "inputs")
            exits = [json.loads((WORK / (tag + ".exit.json")).read_text())["exit"]
                     for tag in tags]
            assert exits[0] == exits[1], (case, position, exits)
            if exits[0] == 0:
                outputs = [json.loads((WORK / (tag + ".output.json")).read_text())
                           for tag in tags]
                assert outputs[0] == outputs[1], (case, position, "outputs")
                outcome = "EXACT_RETURN_AND_DRNG_PARITY"
            else:
                assertions = []
                for tag in tags:
                    lines = (WORK / (tag + ".log")).read_text().splitlines()
                    assertions.append([line for line in lines
                                       if line.startswith("Assertion failed:")])
                assert assertions[0] == assertions[1] and len(assertions[0]) == 1
                if (case, position) == (30, 0):
                    assert assertions[0] == [ASSERTION]
                outcome = "EXACT_NATIVE_ASSERTION_PARITY"
            records.append(dict(case=case, position=position, exit=exits[0],
                                outcome=outcome, tags=tags))
    result = dict(status="PASS", meaning="MALFORMED_INPUT_BEHAVIOR_PARITY",
                  mutation_pairs=len(records), native_processes=len(jobs),
                  immutable_inputs_unchanged=True, records=records,
                  scope="Exact seeded inputs and either complete outputs/DRNG or matching native assertion.",
                  limitations="Reference native assertions remain observable; this does not establish malformed-input rejection or robustness.")
    save(WORK / "result.json", result)
    save(WORK / "manifest.json", {
        str(path.relative_to(WORK)): sha(path) for path in WORK.rglob("*")
        if path.is_file() and path.name != "manifest.json"})
    print(json.dumps(result, indent=2), flush=True)


if __name__ == "__main__":
    if sys.argv[1:2] == ["probe"]:
        probe(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    else:
        main()
