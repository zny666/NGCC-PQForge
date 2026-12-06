"""Isolated exact-representative whole PolarLAC transform screen."""
from next_pair import H, R, run, save, sha
from next_small_hash_trial import BASELINE
import json
import statistics


def root(k):
    return pow(3, int(f"{k:07b}"[::-1], 2), 257)


def assembly():
    lines = ["/* Whole N=256 Q=257 transforms; caller-saved registers only. */",
             "#ifdef __APPLE__", "#define F _pqf_polarlac_ntt",
             "#define I _pqf_polarlac_intt", "#else",
             "#define F pqf_polarlac_ntt", "#define I pqf_polarlac_intt",
             "#endif", ".text"]
    tables = []
    def emit(*s):
        lines.extend(s)
    def constant(zs):
        assert len(zs) == 8
        tables.extend(zs + [((z * -255 + 32768) % 65536) - 32768 for z in zs])
    def loadz():
        emit("ldp q16, q19, [x9], #32")
    def product():
        emit("smull v2.4s, v1.4h, v16.4h",
             "smull2 v3.4s, v1.8h, v16.8h",
             "mul v4.8h, v1.8h, v19.8h",
             "smull v5.4s, v4.4h, v18.4h",
             "smull2 v6.4s, v4.8h, v18.8h",
             "sub v2.4s, v2.4s, v5.4s",
             "sub v3.4s, v3.4s, v6.4s",
             "shrn v7.4h, v2.4s, #16",
             "shrn2 v7.8h, v3.4s, #16")
    def butterfly(inv):
        if inv:
            emit("sub v4.8h, v0.8h, v1.8h",
                 "add v0.8h, v0.8h, v1.8h", "mov v1.16b, v4.16b")
            product()
            emit("mov v1.16b, v7.16b")
        else:
            product()
            emit("sub v1.8h, v0.8h, v7.8h", "add v0.8h, v0.8h, v7.8h")
    def high(inv):
        for length in ([16,32,64,128] if inv else [128,64,32,16]):
            group = f"L{'i' if inv else 'f'}{length}g"
            inner = f"L{'i' if inv else 'f'}{length}v"
            emit("mov x1, x0", f"mov w2, #{128 // length}", group + ":")
            loadz()
            emit("mov x3, x1", f"add x4, x1, #{length*2}",
                 f"mov w5, #{length//8}", inner + ":",
                 "ldr q0, [x3]", "ldr q1, [x4]")
            butterfly(inv)
            emit("str q0, [x3], #16", "str q1, [x4], #16",
                 "subs w5, w5, #1", "b.ne " + inner,
                 f"add x1, x1, #{length*4}", "subs w2, w2, #1", "b.ne " + group)
    def tail(inv):
        label = "Litail" if inv else "Lftail"
        emit("mov x1, x0", "mov w2, #16", label + ":",
             "ldp q0, q1, [x1]")
        for length in ([2,4,8] if inv else [8,4,2]):
            if length < 8:
                shape = "2d" if length == 4 else "4s"
                emit(f"uzp1 v20.{shape}, v0.{shape}, v1.{shape}",
                     f"uzp2 v21.{shape}, v0.{shape}, v1.{shape}",
                     "mov v0.16b, v20.16b", "mov v1.16b, v21.16b")
            loadz()
            butterfly(inv)
            if length < 8:
                emit(f"zip1 v20.{shape}, v0.{shape}, v1.{shape}",
                     f"zip2 v21.{shape}, v0.{shape}, v1.{shape}",
                     "mov v0.16b, v20.16b", "mov v1.16b, v21.16b")
        emit("stp q0, q1, [x1], #32", "subs w2, w2, #1", "b.ne " + label)
    for inv in (False, True):
        name, table = ("I", "Litable") if inv else ("F", "Lftable")
        emit(".p2align 4", ".globl " + name, name + ":",
             f"adrp x9, {table}@PAGE", f"add x9, x9, {table}@PAGEOFF",
             "mov w6, #257", "dup v18.8h, w6")
        before = len(tables)
        if not inv:
            high(False)
            for k in range(1,16): constant([root(k)] * 8)
        tail(inv)
        for block in range(16):
            if inv:
                constant([257-root(127-(4*block+j)) for j in range(4) for _ in range(2)])
                constant([257-root(127-(64+2*block+j)) for j in range(2) for _ in range(4)])
                constant([257-root(127-(96+block))] * 8)
            else:
                constant([root(16+block)] * 8)
                constant([root(32+2*block+j) for j in range(2) for _ in range(4)])
                constant([root(64+4*block+j) for j in range(4) for _ in range(2)])
        if inv:
            high(True)
            for k in range(112,127): constant([257-root(127-k)] * 8)
            loadz()
            constant([255]*8)
            emit("mov x1, x0", "mov w2, #32", "Liscale:", "ldr q1, [x1]")
            product()
            emit("str q7, [x1], #16", "subs w2, w2, #1", "b.ne Liscale")
        emit("ret")
        chunk = tables[before:]
        # Place aligned constants in text after the return, never on an execution path.
        emit(".p2align 4", table + ":")
        for i in range(0, len(chunk), 8):
            emit(".short " + ", ".join(map(str, chunk[i:i+8])))
    return "\n".join(lines) + "\n"


def main():
    lane = H / "polarlac-whole-screen-01"
    lane.mkdir()
    (lane / "whole.S").write_text(assembly())
    run(lane, "compile", ["clang", "-O2", "-std=gnu11", "-fwrapv",
                          H / "next_polarlac_whole_micro.c", lane / "whole.S", "-o", lane / "runner"])
    run(lane, "correctness", [lane / "runner", BASELINE / "kem-30/lib/libPOLARLAC-Light.so", "check"])
    run(lane, "timing", [lane / "runner", BASELINE / "kem-30/lib/libPOLARLAC-Light.so", "time"])
    raw = json.loads((lane / "timing.log").read_text())
    assert len(raw["records"]) == 360
    for inv in (0,1):
        for batch in range(90):
            rows = [r for r in raw["records"] if r["batch"] == batch and r["inverse"] == inv]
            assert len(rows) == 2 and rows[0]["checksum"] == rows[1]["checksum"]
    stats = {}
    gains = {}
    for inv in (0,1):
        key = "inverse" if inv else "forward"
        stats[key] = {clock: {side: {metric: getter([r[clock]/4096 for r in raw["records"]
                                                  if r["inverse"] == inv and r["side"] == side])
                                    for metric,getter in (("mean",statistics.mean),("median",statistics.median))}
                             for side in ("reference","candidate")} for clock in ("wall_ns","cpu_ns")}
        gains[key] = {clock: {metric: 100*(1-v["candidate"][metric]/v["reference"][metric])
                              for metric in ("mean","median")} for clock,v in stats[key].items()}
    save(lane / "summary.json", dict(status="PASS",transform_only=True,stats=stats,
                                    reduction_percent=gains,assembly_sha256=sha(lane/"whole.S")))
    print(json.dumps(gains, indent=2), flush=True)


if __name__ == "__main__":
    main()
