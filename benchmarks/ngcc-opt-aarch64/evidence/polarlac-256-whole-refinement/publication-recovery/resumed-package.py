def package(t,p):
    work=t.lane/p;accepted=json.loads((work/"coverage-acceptance/acceptance.json").read_text())
    dest=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-whole-refinement")
    assert not dest.exists();dest.mkdir()
    copy=old.text_copy
    for src,rel in ((work/"coverage-acceptance/acceptance.json","acceptance.json"),
        (t.lane/"frozen-inputs.json","frozen-inputs.json"),(t.lane/"runner-freeze.json","runner-freeze.json"),
        (work/"main-source-scope.json","main-source-scope.json")):copy(src,dest/rel)
    previous=[row for row in json.loads((t.lane/"previous-table-rows.json").read_text()) if row["parameter"]==p]
    (dest/"previous").mkdir()
    save(dest/"previous/table-rows.json",previous)
    prior=R/"benchmarks/ngcc-opt-aarch64/evidence"/(p.lower()+"-new-coverage")
    prior_report.validate(prior)
    for path in prior.rglob("*"):
        if path.is_file():copy(path,dest/"previous/evidence"/path.relative_to(prior))
    for path in (t.lane/"prior-overlay").rglob("*"):
        if path.is_file():copy(path,dest/"previous/overlay"/path.relative_to(t.lane/"prior-overlay"))
    for side in ("current","candidate","parent","main"):
        rec=old.receipt(t,p,side);base=t.lane/side/p
        for suffix in ("json","log"):copy(base/"build"/(t.identity+".build."+suffix),dest/side/("build."+suffix))
        for rel in rec["inputs_sha256"]:copy(Path(rec["source_snapshot"])/rel,dest/side/"source"/rel)
        for name in ("api","oracle","runner-abi","symmetric"):copy(work/(name+"-"+side+".json"),dest/side/(name+".json"))
        for path in (work/("api-records-"+side)).iterdir():copy(path,dest/side/"api-records"/path.name)
    for side,closure in accepted["closure_sha256"].items():
        for path in closure:copy(Path(path),dest/"compiled-closure"/side/path.lstrip("/"))
    for tag in accepted["raw_sha256"]:
        copy(work/(tag+".json"),dest/"raw"/(tag+".json"))
        for suffix in (".command.json",".exit.json",".log"):copy(work/(tag+suffix),dest/"runner-replay"/(tag+suffix))
    for side in ("reference","current","candidate","parent","main"):
        for path in (work/("kat-"+side)).glob("KAT_*.txt"):copy(path,dest/"generated-kat"/side/path.name)
    for tag in ("native-symmetric","native-sanitized","native-sanitized-compile","allocation","allocation-compile"):
        for suffix in (".json",".log",".command.json",".exit.json"):
            path=work/(tag+suffix)
            if path.exists():copy(path,dest/"native-symmetric"/path.name)
    for side in ("current","candidate","parent","main"):
        for suffix in (".log",".command.json",".exit.json"):copy(work/("whole-oracle-"+side+suffix),dest/"whole-oracle"/("whole-oracle-"+side+suffix))
    screen=H/"polarlac-large-screen-01"
    for path in (screen/p).iterdir():
        if path.is_file() and path.name!="runner":copy(path,dest/"transform-screen"/path.name)
    for path in (Path(__file__),H/"next_polarlac_large_trial.py",H/"next_polarlac_large_report.py",
        H/"next_polarlac_large_screen.py",H/"next_polarlac_large_micro.c",H/"next_polarlac_report.py",
        H/"next_polarlac_family_trial.py",H/"next_polarlac_family_report.py",H/"next_polarlac_whole_resume.py",
        H/"next_coverage_release.py",H/"next_coverage_resume.py",H/"next_pair.py",work/"independent-kem-audit.py",
        work/"independent-main-gate.py",
        *[t.lane/name for name in ("kem_api_check.py","api-helper-adaptation.json","test_sm3.py","test_drng.py","test_native.c","test_alloc.c")]):
        copy(path,dest/"tools"/path.name)
    save(dest/"publication.json",dict(workflow=report.WORKFLOW,state="RELEASED",decision="PROMOTE",
        candidate_id=t.identity,parameter=p,statistics=accepted["statistics"],samples_per_side=90,native_limit=4,
        comparison_scope="已接受 SM3 优化实现→加入整段 NTT/INTT（同批测量增量）",
        current_control="Frozen accepted SM3 assembly overlay.",actual_main_verified=True))
    save(dest/"parent-review.json",dict(status="PASS",decision="PROMOTE",statistics=accepted["statistics"],raw_sha256=accepted["raw_sha256"]))
    wall=accepted["statistics"]["wall"]
    gain={side:{metric:100*(1-wall["candidate"]["end_to_end"][metric]/wall[side]["end_to_end"][metric])
        for metric in ("mean_us","median_us")} for side in ("reference","current")}
    (dest/"README.md").write_text(f"""# {p} 整段 NTT/INTT 优化证据

使用参数独立的 AArch64 整段变换，保留已接受的 SM3/XOF/DRNG 实现。
完整 KEM 相对此前优化实现均值耗时降低 {gain['current']['mean_us']:.2f}%，中位数降低 {gain['current']['median_us']:.2f}%；
相对参考实现分别降低 {gain['reference']['mean_us']:.2f}%、{gain['reference']['median_us']:.2f}%。
参考、冻结当前和候选各 90 个样本，三批轮换；墙钟均值、中位数相对两组对照均降低至少 1%，CPU 均改善。
完整 API 输出、30 条随机数状态记录、60 次交叉解封装、逐密文字节与私钥篡改、NULL/长度、整数模型、ABI、
SM3/XOF/DRNG 差分、100 条生成 KAT、父级与实际仓库重建、编译依赖和标志核对通过。
辅助代码通过 ASan/UBSan；汇编本体未插桩，生成 KAT 未宣称官方向量。
原对比表四行和此前九份原始样本及源码证据保存在 previous/，正式对比表直接替换对应数据。
收益限于本机及本测量负载。
""")
    save(dest/"manifest.json",{str(f.relative_to(dest)):sha(f) for f in dest.rglob("*") if f.is_file() and f.name!="manifest.json"})
    report.validate(dest)
    return dest,accepted,gain
