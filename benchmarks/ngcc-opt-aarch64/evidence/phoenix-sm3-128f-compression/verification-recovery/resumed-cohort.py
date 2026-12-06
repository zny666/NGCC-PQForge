def resume_cohort():
    t=TRIAL;t.frozen();work=t.lane/P
    fp=verify(t,P,"current");assert verify(t,P,"candidate")==fp
    for side in ("reference","current","candidate"):kat(t,P,side)
    for batch,order in enumerate((("reference","current","candidate"),("candidate","reference","current"),("current","candidate","reference"))):
        for side in order:
            tag=f"formal-{side}-{batch}"
            run(work,tag,[t.lane/"timing-runner","speed-cpu",t.module(P,side),"30",work/(tag+".json"),"56"])
    result,hashes,checksums,decision=recompute(work,t.identity,P);assert checksums==fp
    save(work/"timing-review.json",dict(status="PASS",statistics=result,raw_sha256=hashes,decision=decision,publication_pending=True))
    gains={clock:{s:{m:100*(1-v["candidate"]["end_to_end"][m]/v[s]["end_to_end"][m])
        for m in ("mean_us","median_us")} for s in ("reference","current")} for clock,v in result.items()}
    print("PHOENIX SM3 FULL SIGNATURE",decision,json.dumps(gains),flush=True)
    if decision=="PROMOTE":
        t.build(P,"parent");assert verify(t,P,"parent")==fp;kat(t,P,"parent")
    t.frozen();save(t.lane/"cohort-completed.json",dict(status="PASS",decisions={P:decision},gains=gains,publication_pending=True))
    print("PHOENIX SM3 COHORT FINISHED",decision,flush=True)
