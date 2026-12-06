"""Independent rotated full-KEM confirmation using clean digest binaries."""
import json
import next_focus_compass_kem_digest_gates as adapter
from next_pair import run, save, sha

g = adapter.gate
L = g.C / "focus-compass-kem-digest-confirm-r175"

if __name__ == "__main__":
    assert json.loads((g.G / "completed.json").read_text())["status"] == "PASS"
    L.mkdir()
    decisions = {}
    for p in g.t.PARAMETERS:
        work = L / p
        work.mkdir()
        modules = {s:g.module(p, "parent" if s == "candidate" else s) for s in ("reference", "current", "candidate")}
        for batch, order in enumerate((("candidate","current","reference"),
                                       ("current","reference","candidate"),
                                       ("reference","candidate","current"))):
            for side in order:
                tag = f"formal-{side}-{batch}"
                run(work, tag, [g.t.LANE/"timing-runner","speed-cpu",modules[side],
                     "30",work/(tag+".json"),"56","1"])
        import sys
        sys.path.insert(0, str(g.R / "tools"))
        from verify_compass_matrix4_evidence import recompute as matrix_recompute
        st, hashes, fp, decision = matrix_recompute(work, "kem-11", p)
        save(work/"confirmation.json",dict(status="PASS",decision=decision,statistics=st,
             raw_sha256=hashes,fingerprints=fp,modules={s:sha(m) for s,m in modules.items()}))
        decisions[p] = decision
        print("COMPASS KEM DIGEST CLEAN CONFIRMATION",p,decision,
            {m:100*(1-st["wall"]["candidate"]["end_to_end"][m]/
                       st["wall"]["current"]["end_to_end"][m])
             for m in ("mean_us","median_us")},flush=True)
    save(L/"completed.json",dict(status="PASS",decisions=decisions))
