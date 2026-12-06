"""r86 arithmetic rewrite: BCAX chi, EOR3 parity and XAR rotations."""
import json
import re
import sys
from pathlib import Path
import shutil
from next_pair import H, C, save, sha
import next_zc1536 as prior
from next_hash_trial_verify import prepare, kat


def assembly(symbol):
    text = prior.assembly(symbol)
    text = text.replace("    cbz w2, 2f", "    cbz w2, 2f\n    movi v31.2d, #0")
    text, chi = re.subn(
        r"    bic v24\.16b, v(\d+)\.16b, v(\d+)\.16b\n    eor v(\d+)\.16b, v\3\.16b, v24\.16b",
        lambda m: f"    bcax v{m[3]}.16b, v{m[3]}.16b, v{m[1]}.16b, v{m[2]}.16b", text)
    assert chi == 12
    text, parity = re.subn(
        r"    eor v(\d+)\.16b, v(\d+)\.16b, v(\d+)\.16b\n    eor v\1\.16b, v\1\.16b, v(\d+)\.16b",
        lambda m: f"    eor3 v{m[1]}.16b, v{m[2]}.16b, v{m[3]}.16b, v{m[4]}.16b", text)
    assert parity == 4
    text, rotate = re.subn(
        r"    ushr v(\d+)\.2d, v(\d+)\.2d, #(\d+)\n    sli v\1\.2d, v\2\.2d, #(\d+)",
        lambda m: f"    xar v{m[1]}.2d, v{m[2]}.2d, v31.2d, #{m[3]}"
        if int(m[3])+int(m[4]) == 64 else (_ for _ in ()).throw(AssertionError()), text)
    assert rotate == 16
    return text.replace("/* 24 lanes", "/* SHA3 BCAX/EOR3/XAR arithmetic. 24 lanes")


class CoverageSHA3(prior.Coverage1536):
    def stage_coverage(self, group):
        super().stage_coverage(group)
        overlay = self.lane/"candidate/project/vendor/ngcc-opt-aarch64"/self.identity
        (overlay/"asm/rounds1536.S").write_text(assembly(f"pqf_zc{group}1536_rounds"))
        config = json.loads((overlay/"implementation.json").read_text())
        config["required_features"] = ["sha3"]
        config["description"] += " Uses SHA3 BCAX/EOR3/XAR arithmetic."
        save(overlay/"implementation.json", config)
        record = json.loads((self.lane/"frozen-inputs.json").read_text())
        record["sources"] = {str(p.relative_to(self.lane)): sha(p)
            for p in (self.lane/"candidate/project").rglob("*") if p.is_file() and not p.is_symlink()}
        record["helpers"][str(Path(__file__))] = sha(__file__)
        record["prior_attempt"] = str(prior.selected(group).lane)
        save(self.lane/"frozen-inputs.json", record)
        shutil.copy2(__file__, self.lane/Path(__file__).name)
        self.frozen()
        print("SHA3 STAGED", group, flush=True)


def selected(group):
    i, parameters = prior.GROUPS[group]
    return CoverageSHA3(i, parameters, C/f"zc1536-sha3-{group}-r86",
                        C/"feilian512-breadth-r23", __file__)


def cohort(group):
    trial = selected(group)
    trial.frozen()
    prepare(trial)
    decisions = {}
    for p in trial.parameters:
        (trial.lane/p).mkdir()
        prior.verify(trial, p, "reference")
        trial.build(p, "candidate")
        fingerprints = prior.verify(trial, p, "candidate")
        for side in ("reference", "current", "candidate"):
            kat(trial, p, side)
        promote = trial.timing(p, fingerprints)
        decisions[p] = "PROMOTE" if promote else "HOLD"
        if promote:
            trial.build(p, "parent")
            assert prior.verify(trial, p, "parent") == fingerprints
            kat(trial, p, "parent")
        save(trial.lane/p/"parameter-completed.json", dict(status="PASS", decision=decisions[p], publication_pending=True))
    trial.frozen()
    save(trial.lane/"cohort-completed.json", dict(status="PASS", decisions=decisions, publication_pending=True))
    print("1536 SHA3 COHORT FINISHED", group, decisions, flush=True)


if __name__ == "__main__":
    action, group = sys.argv[1:]
    if action == "setup":
        selected(group).stage_coverage(group)
    else:
        assert action == "cohort"
        cohort(group)
