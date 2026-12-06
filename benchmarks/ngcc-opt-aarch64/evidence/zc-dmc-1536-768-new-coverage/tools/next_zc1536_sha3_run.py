"""r87 uses the builder's verified Darwin FEAT_SHA3 identifier."""
import json
from pathlib import Path
import shutil
import sys
from next_pair import C, save, sha
import next_zc1536_sha3 as fused


class Trial(fused.CoverageSHA3):
    def stage_coverage(self, group):
        super().stage_coverage(group)
        overlay = self.lane/"candidate/project/vendor/ngcc-opt-aarch64"/self.identity
        config = json.loads((overlay/"implementation.json").read_text())
        assert config["required_features"] == ["sha3"]
        config["required_features"] = ["FEAT_SHA3"]
        save(overlay/"implementation.json", config)
        record = json.loads((self.lane/"frozen-inputs.json").read_text())
        record["sources"] = {str(p.relative_to(self.lane)): sha(p)
            for p in (self.lane/"candidate/project").rglob("*") if p.is_file() and not p.is_symlink()}
        record["helpers"][str(Path(__file__))] = sha(__file__)
        record["failed_feature_identifier_attempt"] = str(C/f"zc1536-sha3-{group}-r86")
        save(self.lane/"frozen-inputs.json", record)
        shutil.copy2(__file__, self.lane/Path(__file__).name)
        self.frozen()
        print("FEAT_SHA3 STAGED", group, flush=True)


def selected(group):
    i, parameters = fused.prior.GROUPS[group]
    return Trial(i, parameters, C/f"zc1536-sha3-{group}-r87", C/"feilian512-breadth-r23", __file__)


if __name__ == "__main__":
    action, group = sys.argv[1:]
    if action == "setup":
        selected(group).stage_coverage(group)
    else:
        assert action == "cohort"
        fused.selected = selected
        fused.cohort(group)
