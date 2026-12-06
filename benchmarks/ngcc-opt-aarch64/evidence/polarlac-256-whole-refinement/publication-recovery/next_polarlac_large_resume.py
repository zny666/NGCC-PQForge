"""Resume evidence packaging after missing previous directory, without native reruns."""
from next_pair import H,R,save,sha
import next_polarlac_large_release as original
import next_polarlac_large_report as report
import csv
import fcntl
import inspect
import io
import json
from pathlib import Path
import shutil


def main():
    t=original.TRIAL;t.frozen()
    recovery=t.lane/"publication-recovery-01";recovery.mkdir()
    shutil.copy2(H/"next_polarlac_large_release.py",recovery/"original-release.py")
    save(recovery/"failure.json",dict(error="FileNotFoundError: previous/table-rows.json parent missing",
        native_gates_completed=True,formal_table_unchanged=True,original_helper_sha256=sha(H/"next_polarlac_large_release.py")))
    source=inspect.getsource(original.package)
    before='save(dest/"previous/table-rows.json",previous)'
    assert source.count(before)==1
    source=source.replace(before,'(dest/"previous").mkdir()\n    '+before)
    path=recovery/"resumed-package.py";path.write_text(source)
    scope=dict(vars(original));exec(compile(source,str(path),"exec"),scope)
    decisions=json.loads((t.lane/"cohort-completed.json").read_text())["decisions"]
    promoted=[p for p in t.parameters if decisions[p]=="PROMOTE"]
    results={};replacements={}
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        table=R/"benchmarks/ngcc-opt-aarch64/comparison.csv";before=table.read_bytes()
        rows=list(csv.DictReader(io.StringIO(before.decode())))
        previous=json.loads((t.lane/"previous-table-rows.json").read_text())
        for p in t.parameters:
            acceptance=json.loads((t.lane/p/"coverage-acceptance/acceptance.json").read_text())
            stats,hashes,fp,decision=report.recompute(t.lane/p,t.identity,p)
            assert (decision,stats,hashes,fp)==(decisions[p],acceptance["statistics"],acceptance["raw_sha256"],acceptance["fingerprints"])
            for closure in acceptance["closure_sha256"].values():
                for filename,value in closure.items():assert sha(filename)==value
            if p not in promoted:continue
            assert acceptance["actual_main_verified"] and acceptance["normalized_flags"]["main"]==acceptance["normalized_flags"]["candidate"]
            actual=original.old.receipt(t,p,"main");candidate=original.old.receipt(t,p,"candidate")
            original.main_scope(t,p,candidate,actual)
            selected=[r for r in rows if (r["candidate_id"],r["parameter"])==(t.identity,p)]
            assert selected==[r for r in previous if r["parameter"]==p] and len(selected)==4
            dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-whole-refinement")
            assert dest.exists() and not (dest/"publication.json").exists()
            shutil.move(str(dest),str(recovery/("incomplete-"+p)))
            dest,accepted,gain=scope["package"](t,p);results[p]=gain
            for file in (Path(__file__),path,recovery/"failure.json",recovery/"original-release.py"):
                original.old.text_copy(file,dest/"publication-recovery"/file.name)
            save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
            report.validate(dest)
            for row in selected:
                new=dict(row);values=accepted["statistics"]["wall"]["candidate"][row["operation"]]
                new.update({k:str(v) if k=="samples" else f"{v:.6f}" for k,v in values.items()})
                replacements[(p,row["operation"])]=new
        updated=[replacements.get((r["parameter"],r["operation"]),r) if r["candidate_id"]==t.identity else r for r in rows]
        assert len(updated)==len(rows)
        for old,new in zip(rows,updated):
            if old["parameter"] not in promoted or old["candidate_id"]!=t.identity:assert old==new
        stream=io.StringIO();writer=csv.DictWriter(stream,fieldnames=rows[0].keys(),lineterminator="\n");writer.writeheader();writer.writerows(updated)
        table.write_text(stream.getvalue())
        entry=R/"benchmarks/ngcc-opt-aarch64/README.md"
        entry.write_text(entry.read_text()+"\n"+" ".join(f"[{p} 整段变换优化验证证据](evidence/{p.lower()}-whole-refinement/README.md)。" for p in promoted)+"\n")
        save(t.lane/"released.json",dict(status="PASS",parameters=promoted,decisions=decisions,replaced_rows=4*len(promoted),
            previous_table_sha256=__import__("hashlib").sha256(before).hexdigest(),table_sha256=sha(table),
            actual_main_verified=True,prior_raw_preserved=True,reductions_percent=results,packaging_failure_preserved=True))
    save(recovery/"summary.json",dict(status="PASS",native_steps_reused=True,formal_table_replaced=True))
    print("POLARLAC REFINEMENT RESUMED RELEASE",json.dumps(results),flush=True)


if __name__=="__main__":main()
