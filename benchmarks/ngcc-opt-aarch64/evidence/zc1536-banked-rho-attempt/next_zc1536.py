"""New r84 1536-bit coverage; all published 1280 sources frozen unchanged."""
import json
from pathlib import Path
import shutil
import sys
from next_pair import H, R, C, PY, budget, save, sha
import next_zc_coverage as base
from next_hash_trial_verify import prepare, kat
from next_zc1536_model import digest

GROUPS = {g: (i, [f"ZC-{n}-1536-{b}" for b in (512, 768, 1024)])
          for g, i, n in (("dm", "hash-30", "DM"), ("dmc", "hash-31", "DMC"), ("edmc", "hash-32", "EDMC"))}
SUITE = H/"zc1536-r84-suite"


def assembly(symbol):
    lines = [
        "/* 24 lanes resident in caller-saved SIMD registers across every round.",
        " * x0 state, x1 constants, w2 rounds. No stack, calls or callee-saved registers. */",
        "#ifdef __APPLE__", f"#define LEAF _{symbol}", "#else", f"#define LEAF {symbol}",
        "#endif", ".text", ".p2align 4", ".globl LEAF", "LEAF:", "    cbz w2, 2f"]
    regs = [0, 1, 2, 3, 4, 5, 6, 7, 16, 17, 18, 19]
    for i in range(0, 12, 2):
        lines.append(f"    ldp q{regs[i]}, q{regs[i+1]}, [x0, #{16*i}]")
    lines += ["1:", "    ldr x3, [x1], #8", "    fmov d24, x3", "    eor v0.16b, v0.16b, v24.16b"]
    for i in range(4):
        for a, b, c in ((i, i+4, i+16), (i+4, i+16, i), (i+16, i, i+4)):
            lines += [f"    bic v24.16b, v{c}.16b, v{b}.16b",
                      f"    eor v{a}.16b, v{a}.16b, v24.16b"]
    def rho():
        nonlocal lines
        for i, (a, b) in enumerate(((6, 7), (7, 4), (4, 5), (5, 6))):
            lines.append(f"    ext v{20+i}.16b, v{a}.16b, v{b}.16b, #8")
        for i in range(4):
            lines += [f"    ushr v{4+i}.2d, v{20+i}.2d, #61",
                      f"    sli v{4+i}.2d, v{20+i}.2d, #3"]
        for i, (a, b) in enumerate(((17, 18), (18, 19), (19, 16), (16, 17))):
            lines.append(f"    ext v{20+i}.16b, v{a}.16b, v{b}.16b, #8")
        for i in range(4):
            lines.append(f"    mov v{16+i}.16b, v{20+i}.16b")
    rho()
    for i in range(4):
        lines += [f"    eor v{20+i}.16b, v{i}.16b, v{4+i}.16b",
                  f"    eor v{20+i}.16b, v{20+i}.16b, v{16+i}.16b"]
    for i in range(4):
        lines.append(f"    ext v{24+i}.16b, v{20+(i-1)%4}.16b, v{20+i}.16b, #8")
    for i in range(4):
        lines += [f"    ushr v28.2d, v{24+i}.2d, #44",
                  f"    sli v28.2d, v{24+i}.2d, #20",
                  f"    ushr v29.2d, v{24+i}.2d, #8",
                  f"    sli v29.2d, v{24+i}.2d, #56",
                  "    eor v28.16b, v28.16b, v29.16b"]
        for reg in (i, i+4, i+16):
            lines.append(f"    eor v{reg}.16b, v{reg}.16b, v28.16b")
    rho()
    lines += ["    subs w2, w2, #1", "    b.ne 1b"]
    for i in range(0, 12, 2):
        lines.append(f"    stp q{regs[i]}, q{regs[i+1]}, [x0, #{16*i}]")
    return "\n".join(lines+["2:", "    ret", ""]) 


class Coverage1536(base.Coverage):
    def stage_coverage(self, group):
        super().stage_coverage(group)
        overlay = self.lane/"candidate/project/vendor/ngcc-opt-aarch64"/self.identity
        config = json.loads((overlay/"implementation.json").read_text())
        name = {"dm": "DM", "dmc": "DMC", "edmc": "EDMC"}[group]
        reference = R/f"vendor/ngcc/{self.identity}/ZC-{name}/Implementations/lib/low/ZuD-1536"
        dest = overlay/"glue/1536/plain"
        dest.mkdir(parents=True)
        shutil.copy2(reference/"ZuD1536.h", dest.parent/"ZuD1536.h")
        shutil.copy2(reference/"plain/ZuD1536-plain.h", dest/"ZuD1536-plain.h")
        text = (reference/"plain/ZuD1536-plain.c").read_text()
        symbol = f"pqf_zc{group}1536_rounds"
        suffix = f"""
extern void {symbol}(ZuD1536_plain64_state *, const uint64_t *, unsigned int);
void ZuD1536_plain_Permute_Nrounds(ZuD1536_plain64_state *state, unsigned int nr)
{{
    if (nr > ZUD1536_MAXROUNDS) nr = ZUD1536_MAXROUNDS;
    {symbol}(state, RC + ZUD1536_MAXROUNDS - nr, nr);
}}
void ZuD1536_plain_Permute_6rounds(ZuD1536_plain64_state *state)
{{
    {symbol}(state, RC + 6, 6);
}}
void ZuD1536_plain_Permute_12rounds(ZuD1536_plain64_state *state)
{{
    {symbol}(state, RC, 12);
}}
"""
        (dest/"ZuD1536-plain.c").write_text(text[:text.index("void ZuD1536_plain_Permute_Nrounds")]+suffix)
        (overlay/"asm/rounds1536.S").write_text(assembly(symbol))
        config["assembly"].append("asm/rounds1536.S")
        for p in self.parameters:
            config["overrides"][p] = {"replace": {"ZuD1536-plain.c": "glue/1536/plain/ZuD1536-plain.c"}}
        config["description"] += " 1536-bit coverage uses 24-lane register-resident NEON arithmetic; reference glue and sponge retained."
        save(overlay/"implementation.json", config)
        record = json.loads((self.lane/"frozen-inputs.json").read_text())
        record["sources"] = {str(p.relative_to(self.lane)): sha(p)
                            for p in (self.lane/"candidate/project").rglob("*")
                            if p.is_file() and not p.is_symlink()}
        helpers = [Path(__file__), H/"next_zc1536_model.py",
                   SUITE/"parent_hash_api.py", SUITE/"parent_zc_oracle.py"]
        record["helpers"].update({str(p): sha(p) for p in helpers})
        save(self.lane/"frozen-inputs.json", record)
        for p in helpers:
            shutil.copy2(p, self.lane/p.name)
        self.frozen()
        print("1536 STAGED", group, flush=True)


def selected(group):
    identity, parameters = GROUPS[group]
    return Coverage1536(identity, parameters, C/f"zc1536-coverage-{group}-r85",
                        C/"feilian512-breadth-r23", __file__)


def configure_suite():
    SUITE.mkdir()
    source = (base.MODELS/"parent_hash_api.py").read_text()
    assert source.count("(704, 448, 192)") == 1
    (SUITE/"parent_hash_api.py").write_text(source.replace("(704, 448, 192)", "(960, 704, 448)"))
    shutil.copy2(H/"next_zc1536_model.py", SUITE/"parent_zc_oracle.py")


def verify(trial, p, side):
    base.MODELS, base.digest = SUITE, digest
    return base.verify(trial, p, side)


def cohort(group):
    trial = selected(group)
    trial.frozen()
    prepare(trial)
    decisions = {}
    for p in trial.parameters:
        (trial.lane/p).mkdir()
        # Calibrate the independent model on the untouched reference first.
        verify(trial, p, "reference")
        trial.build(p, "candidate")
        fingerprints = verify(trial, p, "candidate")
        for side in ("reference", "current", "candidate"):
            kat(trial, p, side)
        promote = trial.timing(p, fingerprints)
        decisions[p] = "PROMOTE" if promote else "HOLD"
        if promote:
            trial.build(p, "parent")
            assert verify(trial, p, "parent") == fingerprints
            kat(trial, p, "parent")
        save(trial.lane/p/"parameter-completed.json",
             dict(status="PASS", decision=decisions[p], publication_pending=True))
    trial.frozen()
    save(trial.lane/"cohort-completed.json",
         dict(status="PASS", decisions=decisions, publication_pending=True))
    print("1536 COHORT FINISHED", group, decisions, flush=True)


if __name__ == "__main__":
    action, *args = sys.argv[1:]
    if action == "suite":
        configure_suite()
    elif action == "setup":
        selected(args[0]).stage_coverage(args[0])
    else:
        assert action == "cohort"
        cohort(args[0])
