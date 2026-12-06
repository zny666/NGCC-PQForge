"""Integrate only accepted digest headers, with complete predecessor rollback."""
import fcntl
import json
import shutil
import next_focus_compass_main_resume as kem_main
import next_focus_compass_digest_gates as signature
import next_focus_compass_kem_digest_gates as kem
from next_pair import H, R, C, save, sha

sg, kg = signature.gate, kem.gate
# Legacy imports share trial objects; bind all lanes after the imports.
sg.T = signature.trial.T
sg.L = sg.T.lane
sg.G = C / "focus-compass-digest-gates-r172"
sg.stream.T = sg.stream.original.T = sg.T
kg.t = kem.trial.t
kg.t.LANE = C / "focus-compass-kem-digest-r171"
kg.G = C / "focus-compass-kem-digest-gates-r174"
kem_main.main.g = kg

def integrate():
    for lane in ("focus-compass-digest-confirm-r173", "focus-compass-kem-digest-confirm-r175"):
        rec = json.loads((C / lane / "completed.json").read_text())
        assert rec["status"] == "PASS" and set(rec["decisions"].values()) == {"PROMOTE"}
    changed = []
    with (H.parent / "main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        try:
            for identity, lane in (("sign-06", sg.L), ("kem-11", kg.t.LANE)):
                control = lane / "current/project/vendor/ngcc-opt-aarch64" / identity
                dest = R / "vendor/ngcc-opt-aarch64" / identity
                for file in control.rglob("*"):
                    if file.is_file():
                        assert sha(file) == sha(dest / file.relative_to(control))
                header = dest / "matrix_stream.h"
                changed.append((header, header.read_bytes()))
                shutil.copy2(lane / "candidate/project/vendor/ngcc-opt-aarch64" / identity / "matrix_stream.h", header)
            for p in sg.T.parameters:
                sg.build(p, "main", R)
                first, _, fp, decision = sg.report.recompute(sg.L / p, "sign-06", p)
                assert decision == "PROMOTE" and sg.verify(p, "main") == fp
                sg.closure(p, "main")
                sg.compare_builds(p, "main")
                values = [sg.kat(p, side)["generated_sha256"] for side in sg.report.SIDES]
                assert all(v == values[0] for v in values)
                confirmation = json.loads((C / "focus-compass-digest-confirm-r173" / p / "confirmation.json").read_text())
                assert confirmation["fingerprints"] == fp
                a = json.loads((sg.G / p / "private-acceptance.json").read_text())
                a.update(actual_main_verified=True, initial_statistics=first,
                         statistics=confirmation["statistics"], raw_sha256=confirmation["raw_sha256"],
                         modules={s:sha(sg.module(p, s)) for s in sg.report.SIDES},
                         closures={s:json.loads((sg.G / p / ("dependencies-"+s+".json")).read_text()) for s in sg.report.SIDES},
                         full_kat_sha256=values[0])
                save(sg.G / p / "main-acceptance.json", a)
                print("SIG DIGEST ACTUAL MAIN PASS", p, flush=True)
            save(sg.G / "main-completed.json", dict(status="PASS", parameters=sg.T.parameters))
            kem_main.main.main()
        except BaseException:
            for header, content in changed:
                header.write_bytes(content)
            save(C / "compass-digest-main-rollback.json", dict(status="RESTORED_ALL_PREDECESSOR_HEADERS"))
            raise
    save(C / "compass-digest-main-completed.json", dict(status="PASS",
         headers={str(path):sha(path) for path, _ in changed}))

if __name__ == "__main__":
    integrate()
