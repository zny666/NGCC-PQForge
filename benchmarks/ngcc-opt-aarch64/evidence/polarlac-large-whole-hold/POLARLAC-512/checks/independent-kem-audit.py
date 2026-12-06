def audit(trial,p):
    trial.frozen()
    work=trial.lane/p
    target=work/"coverage-acceptance"
    target.mkdir()
    statistics_,hashes,fingerprints,decision=recompute(work,trial.identity,p)
    review=json.loads((work/"timing-review.json").read_text())
    assert decision==review["decision"]
    assert hashes==review["raw_sha256"]
    for side in ("reference","current","candidate"):
        for batch in range(3):
            tag=f"formal-{side}-{batch}"
            assert json.loads((work/(tag+".exit.json")).read_text())["exit"]==0
            assert json.loads((work/(tag+".command.json")).read_text())["argv"]==list(map(str,[
                trial.lane/"timing-runner","speed-cpu",trial.module(p,side),"30",work/(tag+".json"),"56"]))
    assert sha(trial.module(p,"current"))!=sha(trial.module(p,"reference"))
    closures={s:closure(trial,p,s,target) for s in ("current","candidate","parent") if decision=="PROMOTE" or s in ("current","candidate")}
    original=json.loads((BASE/"ngcc-build/build.json").read_text())
    entry=next(c for c in original["candidates"] if c["id"]==trial.identity)
    assert entry["build_exit"]==0
    manifest=json.loads((BASE/"modules/modules.json").read_text())
    relative=str(trial.module(p,"reference").relative_to(BASE/"modules"))
    matching=[r for r in manifest["modules"] if r["path"]==relative and r["id"]==trial.identity]
    assert len(matching)==1 and matching[0]["sha256"]==sha(trial.module(p,"reference"))
    assert sha(CLEAN/"vendor/ngcc"/relative)==matching[0]["sha256"]
    lines=[line for line in Path(entry["log"]).read_text().splitlines() if "-Isrc/"+p+" " in line]
    closures["reference"]=dependencies(target,"dependencies-reference",lines,CLEAN/"vendor/ngcc"/trial.identity)
    candidate=receipt(trial,p,"candidate")
    for a,b in (("cflags","compile_flags"),("cxxflags","cxxflags")):
        x=shlex.split(original[a].replace(str(CLEAN),"<PROJECT>"))
        y=shlex.split(candidate[b].replace(str(trial.lane/"candidate/project"),"<PROJECT>"))
        if a=="cflags":
            y.remove("-march=armv8.4-a+crypto+sha3")
        assert sorted(x)==sorted(y)
    kat_hashes=None
    for side in ("reference","current","candidate","parent") if decision=="PROMOTE" else ("reference","current","candidate"):
        files=list((work/("kat-"+side)).glob("KAT_*.txt"))
        assert len(files)==1 and kat_records(files)==100
        values={f.name:sha(f) for f in files}
        if kat_hashes is None:
            kat_hashes=values
        assert values==kat_hashes
    save(target/"acceptance.json",dict(status="PASS",decision=decision,
        statistics=statistics_,raw_sha256=hashes,fingerprints=fingerprints,
        closure_sha256=closures,current_equals_reference=False,reference_flags_equal=True,
        kat_sha256=kat_hashes,generated_kat_records=100,
        baseline_module_record=matching[0],baseline_manifest_sha256=sha(BASE/"modules/modules.json"),
        baseline_build_sha256=sha(BASE/"ngcc-build/build.json"),publication_pending=True))
    print("COVERAGE INDEPENDENT AUDIT PASS",p,decision,flush=True)
