"""Independent timing confirmation using the clean second-build binary."""
import json
import sys
from next_pair import run, save, sha
import next_focus_compass_predecode_gates as adapter
from next_polarlac_large_trial import recompute

g = adapter.gate
L = g.C/"focus-compass-predecode-confirm-r156"
PARAMETERS = ("COMPASS-KEM-128","COMPASS-KEM-384")


def main():
    assert json.loads((g.G/"completed.json").read_text())["status"]=="PASS"
    L.mkdir()
    decisions={}
    for p in PARAMETERS:
        work=L/p
        work.mkdir()
        libraries={s:g.module(p,"parent" if s=="candidate" else s)
                   for s in ("reference","current","candidate")}
        for batch,order in enumerate((("candidate","current","reference"),
                                     ("current","reference","candidate"),
                                     ("reference","candidate","current"))):
            for side in order:
                tag=f"formal-{side}-{batch}"
                run(work,tag,[g.t.LANE/"timing-runner","speed-cpu",libraries[side],
                             "30",work/(tag+".json"),"56","1"])
        stats,hashes,fp,decision=recompute(work,"kem-11",p)
        decisions[p]=decision
        save(work/"confirmation.json",dict(status="PASS",decision=decision,
            statistics=stats,raw_sha256=hashes,fingerprints=fp,
            module_sha256={s:sha(m) for s,m in libraries.items()},
            initial_decision="PROMOTE",publication_pending=True))
        print("COMPASS CLEAN BUILD CONFIRMATION",p,decision,
              {s:{m:100*(1-stats["wall"]["candidate"]["end_to_end"][m]/
                             stats["wall"][s]["end_to_end"][m])
                  for m in ("mean_us","median_us")} for s in ("reference","current")},flush=True)
    save(L/"completed.json",dict(status="PASS",decisions=decisions))


if __name__=="__main__":
    main()
