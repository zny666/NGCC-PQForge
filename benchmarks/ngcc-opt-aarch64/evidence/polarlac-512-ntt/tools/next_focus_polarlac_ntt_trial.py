"""Full KEM trial of exact eight-coefficient forward/inverse butterflies."""
import json
import sys
from pathlib import Path
import next_focus_polarlac_pointwise_trial as base
import next_focus_polarlac_ntt_screen as screen
from next_small_hash_trial import HashTrial
from next_pair import C, R, run, save, sha
sys.path.insert(0, str(R / "tools"))
from verify_polarlac_pointwise_evidence import recompute

T = HashTrial("kem-30", screen.PARAMETERS, C / "focus-polarlac-ntt-kem-r177",
              base.T.runner_lane, __file__)
base.T = base.prior.T = T
base.screen = screen

def setup():
    base.setup()
    receipt = T.lane / "frozen-inputs.json"
    frozen = json.loads(receipt.read_text())
    frozen["helpers"].update({str(Path(__file__)):sha(__file__), str(Path(screen.__file__)):sha(screen.__file__)})
    save(receipt, frozen)

def cohort():
    T.frozen()
    base.prior.prepare(T)
    decisions = {}
    for p in T.parameters:
        d = T.lane / p
        d.mkdir()
        for side in ("current", "candidate"):
            T.build(p, side)
        fp = base.prior.verify(T, p, "current")
        assert base.prior.verify(T, p, "candidate") == fp
        base.prior.native_checks(T, p)
        for side in ("reference", "current", "candidate"):
            base.prior.kat(T, p, side)
        for batch, order in enumerate((("reference","current","candidate"),
                                       ("candidate","reference","current"),
                                       ("current","candidate","reference"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(d, tag, [T.lane/"timing-runner", "speed-cpu", T.module(p,side),
                             "30", d/(tag+".json"), "56", "1"])
        st, hashes, fingerprints, decision = recompute(d, "kem-30", p)
        assert fingerprints == fp
        save(d/"timing-review.json", dict(status="PASS", statistics=st, raw_sha256=hashes,
             fingerprints=fp, decision=decision, publication_pending=True))
        decisions[p] = decision
        print("POLAR NTT FULL KEM",p,decision,
              {side:{m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/st["wall"][side]["end_to_end"][m])
                     for m in ("mean_us","median_us")} for side in ("reference","current")}, flush=True)
    T.frozen()
    save(T.lane/"completed.json",dict(status="PASS",decisions=decisions,publication_pending=True))

if __name__ == "__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
