"""r89 fixed-round scalar resident arithmetic, generic rounds retain checked NEON."""
import json
from pathlib import Path
import shutil
import sys
from next_pair import C, H, save, sha
import next_zc1536_sha3 as fused
from next_zc1536_banked import Trial as BankedTrial
from next_zc1536_scalar_asm import assembly


class Trial(BankedTrial):
    def stage_coverage(self, group):
        super().stage_coverage(group)
        overlay = self.lane/"candidate/project/vendor/ngcc-opt-aarch64"/self.identity
        symbol = f"pqf_zc{group}1536_rounds"
        (overlay/"asm/rounds1536.S").write_text(assembly(symbol))
        glue = overlay/"glue/1536/plain/ZuD1536-plain.c"
        text = glue.read_text()
        declaration = f"extern void {symbol}(ZuD1536_plain64_state *, const uint64_t *, unsigned int);"
        assert text.count(declaration) == 1
        text = text.replace(declaration, declaration+"\n"+
            "\n".join(f"extern void {symbol}_{n}(ZuD1536_plain64_state *, const uint64_t *, unsigned int);" for n in (6, 12)))
        for old, new in ((f"{symbol}(state, RC + 6, 6)", f"{symbol}_6(state, RC + 6, 6)"),
                         (f"{symbol}(state, RC, 12)", f"{symbol}_12(state, RC, 12)")):
            assert text.count(old) == 1
            text = text.replace(old, new)
        glue.write_text(text)
        config = json.loads((overlay/"implementation.json").read_text())
        config["description"] += " Fixed 6/12 rounds use 24-lane scalar register residency and renamed rho columns."
        save(overlay/"implementation.json", config)
        record = json.loads((self.lane/"frozen-inputs.json").read_text())
        record["sources"] = {str(p.relative_to(self.lane)): sha(p)
            for p in (self.lane/"candidate/project").rglob("*") if p.is_file() and not p.is_symlink()}
        for helper in (Path(__file__), H/"next_zc1536_scalar_asm.py"):
            record["helpers"][str(helper)] = sha(helper)
            shutil.copy2(helper, self.lane/helper.name)
        record["preceding_attempt"] = str(C/f"zc1536-banked-{group}-r88")
        save(self.lane/"frozen-inputs.json", record)
        self.frozen()
        print("SCALAR FIXED-ROUND STAGED", group, flush=True)


def selected(group):
    i, parameters = fused.prior.GROUPS[group]
    return Trial(i, parameters, C/f"zc1536-scalar-{group}-r89", C/"feilian512-breadth-r23", __file__)


if __name__ == "__main__":
    action, group = sys.argv[1:]
    if action == "setup":
        selected(group).stage_coverage(group)
    else:
        assert action == "cohort"
        fused.selected = selected
        fused.cohort(group)
