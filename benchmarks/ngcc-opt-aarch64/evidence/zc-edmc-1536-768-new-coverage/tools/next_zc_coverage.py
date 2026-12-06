"""Frozen new-coverage trials; no publication until independent release audit."""
import csv
import ctypes as CT
import fcntl
import importlib.util
import json
from pathlib import Path
import shutil
import sys
from next_pair import H, R, C, PY, budget, run, save, sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare, kat

MODELS = H.parent/"breadth-r05"
sys.path.insert(0, str(MODELS))
from parent_zc_oracle import digest
from parent_hash_api import API
sys.path.insert(0, str(H.parent/"breadth-r06"))
from parent_signature_api import checksum

GROUPS = {
    "dm": ("hash-30", ["ZC-DM-1280-768", "ZC-DM-1280-1024"]),
    "edmc": ("hash-32", ["ZC-EDMC-1280-768", "ZC-EDMC-1280-1024"]),
    "dmc": ("hash-31", ["ZC-DMC-1280-512", "ZC-DMC-1280-768", "ZC-DMC-1280-1024"]),
}


class Coverage(HashTrial):
    def module(self, parameter, side):
        return super().module(parameter, "reference" if side == "current" else side)

    def stage_coverage(self, group):
        with (H.parent/"main-publication.lock").open("a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            self.lane.mkdir()
            root = self.lane/"candidate/project"
            root.mkdir(parents=True)
            for folder in ("tools", "metadata"):
                shutil.copytree(R/folder, root/folder,
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            (root/"vendor").mkdir()
            (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc", target_is_directory=True)
            overlay = root/"vendor/ngcc-opt-aarch64"/self.identity
            overlay.parent.mkdir()
            original = R/"vendor/ngcc-opt-aarch64"/self.identity
            if original.exists():
                shutil.copytree(original, overlay)
                shutil.copytree(original, self.lane/"prior-overlay")
                config = json.loads((overlay/"implementation.json").read_text())
                config["parameters"] += list(self.parameters)
                template = next(iter(config["overrides"].values()))
                for p in self.parameters:
                    config["overrides"][p] = template
            else:
                assert group == "dmc"
                shutil.copytree(R/"vendor/ngcc-opt-aarch64/hash-32", overlay)
                config = json.loads((overlay/"implementation.json").read_text())
                config.update(id=self.identity, parameters=list(self.parameters),
                    description="ZC-DMC-1280 register-resident scalar AArch64 full-round permutation; reference sponge and constants preserved.")
                config["overrides"] = {p: {"replace": {"ZuD1280-plain.c":
                    "glue/plain/ZuD1280-plain.c"}} for p in self.parameters}
                for p in overlay.rglob("*"):
                    if p.is_file() and p.suffix in (".S", ".c"):
                        p.write_text(p.read_text().replace("pqf_zcedmc1280", "pqf_zcdmc1280"))
                reference = R/"vendor/ngcc/hash-31/ZC-DMC/Implementations/lib/low/ZuD-1280/plain/ZuD1280-plain.c"
                text = reference.read_text()
                start = text.index("void ZuD1280_plain_Permute_Nrounds")
                optimized = (overlay/"glue/plain/ZuD1280-plain.c").read_text()
                suffix = optimized[optimized.index("extern void pqf_zcdmc1280_rounds"):]
                (overlay/"glue/plain/ZuD1280-plain.c").write_text(text[:start]+suffix)
            save(overlay/"implementation.json", config)
            table = R/"benchmarks/ngcc-opt-aarch64/comparison.csv"
            shutil.copy2(table, self.lane/"previous-comparison.csv")
            rows = [r for r in csv.DictReader(table.open())
                    if r["candidate_id"] == self.identity and r["parameter"] in self.parameters]
            assert not rows, rows
            save(self.lane/"previous-table-rows.json", rows)
            runner = json.loads((self.runner_lane/"runner-freeze.json").read_text())
            assert sha(self.runner_lane/"timing-runner") == runner["sha256"]
            assert sha(runner["core"]) == runner["core_sha256"]
            shutil.copy2(self.runner_lane/"timing-runner", self.lane/"timing-runner")
            save(self.lane/"runner-freeze.json", runner)
            helpers = [Path(__file__), H/"next_pair.py", H/"next_small_hash_trial.py",
                       H/"next_hash_trial_verify.py", MODELS/"parent_zc_oracle.py",
                       MODELS/"parent_hash_api.py"]
            save(self.lane/"frozen-inputs.json", {
                "identity": self.identity, "parameters": self.parameters,
                "current_control": "No prior assembly coverage; frozen current equals the exact reference module.",
                "reference_receipt": sha(R/"vendor/ngcc/upstream.json"),
                "sources": {str(p.relative_to(self.lane)): sha(p) for p in root.rglob("*")
                            if p.is_file() and not p.is_symlink()},
                "baseline_libraries": {p: sha(self.module(p, "reference")) for p in self.parameters},
                "helpers": {str(p): sha(p) for p in helpers},
                "prior_overlay": {str(p.relative_to(self.lane/"prior-overlay")): sha(p)
                    for p in (self.lane/"prior-overlay").rglob("*") if p.is_file()},
                "publication_pending": True})
            for p in helpers:
                shutil.copy2(p, self.lane/p.name)
        print("COVERAGE STAGED", group, flush=True)

    def timing(self, parameter, fingerprints):
        # Inherited raw assertions require current assembly. Use a frozen local
        # helper with the sole control/backend change; preserve its exact bytes.
        source = (H/"next_small_hash_trial.py").read_text()
        old = 'if side == "reference" else "AArch64_Assembly"'
        assert source.count(old) == 1
        patched = source.replace(old, 'if side in ("reference", "current") else "AArch64_Assembly"')
        path = self.lane/"new_coverage_timing.py"
        if path.exists():
            assert path.read_text() == patched
        else:
            path.write_text(patched)
        spec = importlib.util.spec_from_file_location("coverage_timing", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.HashTrial.timing(self, parameter, fingerprints)


def selected(group):
    identity, parameters = GROUPS[group]
    return Coverage(identity, parameters, C/("zc-coverage-"+group+"-r82"),
                    C/"feilian512-breadth-r23", __file__)


def verify(trial, p, side):
    work = trial.lane/p
    for tag, helper, argv in (
        ("api-"+side, MODELS/"parent_hash_api.py",
         [trial.identity, trial.module(p,"reference"), trial.module(p,side)]),
        ("oracle-"+side, MODELS/"parent_zc_oracle.py",
         [trial.identity, trial.module(p,side)])):
        path = work/(tag+".json")
        with (work/(tag+".log")).open("x") as log:
            result = budget.native_run([PY, "-B", helper, *map(str,argv), str(path)],
                                       stdout=log, stderr=__import__("subprocess").STDOUT)
        save(work/(tag+".exit.json"), {"exit": result.returncode})
        assert result.returncode == 0, str(work/(tag+".log"))
        assert json.loads(path.read_text())["status"] == "PASS"
    bits = int(p.split("-")[-1])
    message = bytes(range(56))
    altered = bytes([128])+message[1:]
    expected = digest(trial.identity, message, 448, bits)
    changed = digest(trial.identity, altered, 448, bits)
    assert expected != changed
    fingerprints = []
    with budget.slot():
        apis = [API(trial.module(p,label)) for label in ("reference", side)]
        for case in range(30):
            seed_bytes = bytes((j+(case >> ((j%8)*8))) & 255 for j in range(48))
            for api in apis:
                seed = (CT.c_ubyte*48).from_buffer_copy(seed_bytes)
                assert api.lib.ngcc_seed(seed,48) == 0
                context = (CT.c_ubyte*165).in_dll(api.lib,"drng_algorithm")
                before = bytes(context)
                for data, target in ((message,expected),(message,expected),(altered,changed)):
                    source = (CT.c_ubyte*56).from_buffer_copy(data)
                    output = (CT.c_ubyte*256)(*([0xA5]*256))
                    assert api.lib.CryptHash(bits,source,448,output) == 0
                    assert bytes(output) == target+bytes([0xA5])*(256-len(target))
                    assert bytes(source) == data and bytes(context) == before
                abi = CT.CDLL(str(trial.lane/"abi.dylib")).pqf_check_abi
                abi.argtypes, abi.restype = [CT.c_void_p]*9, CT.c_int
                output = (CT.c_ubyte*256)(*([0xA5]*256))
                source = (CT.c_ubyte*56).from_buffer_copy(message)
                assert abi(CT.cast(api.lib.CryptHash,CT.c_void_p), CT.c_void_p(bits),
                    source,CT.c_void_p(448),output,*([None]*4)) == 0
                assert bytes(output) == expected+bytes([0xA5])*(256-len(expected))
            fingerprints.append(checksum((altered,expected)))
    save(work/("runner-abi-"+side+".json"), {"status":"PASS","fingerprints":fingerprints,
        "rng_state_bytes":165,"samples":30,"full_output_guards":True,"api_abi":True})
    print("COVERAGE API ORACLE ABI PASS", p, side, flush=True)
    return fingerprints


def cohort(group):
    trial = selected(group)
    trial.frozen()
    prepare(trial)
    decisions = {}
    for p in trial.parameters:
        (trial.lane/p).mkdir()
        trial.build(p,"candidate")
        fingerprints = verify(trial,p,"candidate")
        for side in ("reference","current","candidate"):
            kat(trial,p,side)
        promote = trial.timing(p,fingerprints)
        decisions[p] = "PROMOTE" if promote else "HOLD"
        if promote:
            trial.build(p,"parent")
            assert verify(trial,p,"parent") == fingerprints
            kat(trial,p,"parent")
        save(trial.lane/p/"parameter-completed.json", {
            "status":"PASS","decision":decisions[p],"publication_pending":True})
    trial.frozen()
    save(trial.lane/"cohort-completed.json", {
        "status":"PASS","decisions":decisions,"publication_pending":True})
    print("COVERAGE COHORT FINISHED", group, decisions, flush=True)


if __name__ == "__main__":
    action, group = sys.argv[1:]
    if action == "setup":
        selected(group).stage_coverage(group)
    else:
        assert action == "cohort"
        cohort(group)
