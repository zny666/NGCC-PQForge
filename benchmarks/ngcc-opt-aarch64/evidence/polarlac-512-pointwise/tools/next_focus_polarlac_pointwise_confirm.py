"""Independent timing cohort using the clean second pointwise build."""
import json
from next_pair import C, run, save, sha
import next_focus_polarlac_pointwise_trial as trial
from next_polarlac_large_trial import recompute

T = trial.T
L = C / "focus-polarlac-pointwise-confirm-r166"

if __name__ == "__main__":
    assert json.loads((T.lane / "cohort-completed.json").read_text())["status"] == "PASS"
    T.frozen()
    L.mkdir()
    decisions = {}
    for p in T.parameters:
        d = L / p
        d.mkdir()
        modules = {s: T.module(p, "parent" if s == "candidate" else s)
                   for s in ("reference", "current", "candidate")}
        for batch, order in enumerate((("candidate", "current", "reference"),
                                       ("current", "reference", "candidate"),
                                       ("reference", "candidate", "current"))):
            for side in order:
                tag = f"formal-{side}-{batch}"
                run(d, tag, [T.lane / "timing-runner", "speed-cpu", modules[side],
                             "30", d / (tag + ".json"), "56", "1"])
        st, hashes, fp, decision = recompute(d, "kem-30", p)
        assert fp == json.loads((T.lane / p / "runner-abi-parent.json").read_text())["fingerprints"]
        save(d / "confirmation.json", dict(status="PASS", decision=decision, statistics=st,
             raw_sha256=hashes, fingerprints=fp, modules={s: sha(m) for s,m in modules.items()}))
        decisions[p] = decision
        print("POLAR POINTWISE CLEAN CONFIRMATION", p, decision,
              {m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/
                        st["wall"]["current"]["end_to_end"][m])
               for m in ("mean_us","median_us")}, flush=True)
    save(L / "completed.json", dict(status="PASS", decisions=decisions))
