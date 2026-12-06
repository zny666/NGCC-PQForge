"""Independent rotated cohort of clean COMPASS signature digest binaries."""
import json
import next_focus_compass_digest_gates as adapter
from next_pair import run, save, sha

g = adapter.gate
L = g.C / "focus-compass-digest-confirm-r173"

if __name__ == "__main__":
    assert json.loads((g.G / "parent-completed.json").read_text())["status"] == "PASS"
    L.mkdir()
    decisions = {}
    for p in g.T.parameters:
        work = L / p
        work.mkdir()
        modules = {s: g.module(p, "parent" if s == "candidate" else s)
                   for s in ("reference", "current", "candidate")}
        for batch, order in enumerate((("candidate", "current", "reference"),
                                       ("current", "reference", "candidate"),
                                       ("reference", "candidate", "current"))):
            for side in order:
                tag = f"formal-{side}-{batch}"
                run(work, tag, [g.L / "timing-runner", "speed-cpu", modules[side],
                    "30", work / (tag + ".json"), "56", "1"])
        stats, hashes, fp, decision = g.report.recompute(work, "sign-06", p)
        assert fp == json.loads((g.G / p / "private-acceptance.json").read_text())["fingerprints"]
        save(work / "confirmation.json", dict(status="PASS", decision=decision, statistics=stats,
             raw_sha256=hashes, fingerprints=fp, modules={s:sha(m) for s,m in modules.items()}))
        decisions[p] = decision
        print("COMPASS SIG DIGEST CLEAN CONFIRMATION", p, decision,
            {m:100*(1-stats["wall"]["candidate"]["end_to_end"][m]/
                       stats["wall"]["current"]["end_to_end"][m])
             for m in ("mean_us","median_us")}, flush=True)
    save(L / "completed.json", dict(status="PASS", decisions=decisions))
