"""r88 eliminates row2 moves and combines theta rotations algebraically."""
import json
from pathlib import Path
import shutil
import sys
from next_pair import C, save, sha
import next_zc1536_sha3 as fused
from next_zc1536_sha3_run import Trial as FeatureTrial
from next_zc1536_banked_asm import assembly


class Trial(FeatureTrial):
    def stage_coverage(self, group):
        super().stage_coverage(group)
        overlay = self.lane/"candidate/project/vendor/ngcc-opt-aarch64"/self.identity
        (overlay/"asm/rounds1536.S").write_text(assembly(f"pqf_zc{group}1536_rounds"))
        config = json.loads((overlay/"implementation.json").read_text())
        config["description"] += " Banked row2 rho destinations and algebraic two-XAR theta."
        save(overlay/"implementation.json", config)
        record = json.loads((self.lane/"frozen-inputs.json").read_text())
        record["sources"] = {str(p.relative_to(self.lane)): sha(p)
            for p in (self.lane/"candidate/project").rglob("*") if p.is_file() and not p.is_symlink()}
        for helper in (Path(__file__), Path(__file__).with_name("next_zc1536_banked_asm.py")):
            record["helpers"][str(helper)] = sha(helper)
            shutil.copy2(helper, self.lane/helper.name)
        record["preceding_attempt"] = str(C/f"zc1536-sha3-{group}-r87")
        save(self.lane/"frozen-inputs.json", record)
        self.frozen()
        print("BANKED STAGED", group, flush=True)


def selected(group):
    i, parameters = fused.prior.GROUPS[group]
    return Trial(i, parameters, C/f"zc1536-banked-{group}-r88", C/"feilian512-breadth-r23", __file__)


if __name__ == "__main__":
    action, group = sys.argv[1:]
    if action == "setup":
        selected(group).stage_coverage(group)
    else:
        assert action == "cohort"
        fused.selected = selected
        fused.cohort(group)
