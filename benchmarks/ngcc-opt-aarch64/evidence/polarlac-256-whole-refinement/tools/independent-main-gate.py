def gate(trial,p,probe=False):
    target=trial.lane/p/"coverage-acceptance"
    record=json.loads((target/"acceptance.json").read_text())
    base=trial.lane/"main"/p
    if not (base/"build"/(trial.identity+".build.json")).is_file():
        sys.path.insert(0,str(R/"tools"))
        import importlib.util
        import subprocess
        spec=importlib.util.spec_from_file_location("resumed_main_arm",R/"tools/arm_optimization.py")
        arm=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(arm)
        arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
        arm.build(trial.identity,[p],base/"work",base/"build",jobs=1)
        assert verify(trial,p,"main")==record["fingerprints"]
        kat(trial,p,"main")
    else:
        for tag in ("api-main","oracle-main","runner-abi-main"):
            result=json.loads((trial.lane/p/(tag+".json")).read_text())
            assert result["status"]=="PASS"
        assert json.loads((trial.lane/p/"runner-abi-main.json").read_text())["fingerprints"]==record["fingerprints"]
        assert {f.name:sha(f) for f in (trial.lane/p/"kat-main").glob("KAT_*.txt")}==record["kat_sha256"]
    main_closure=original.closure(trial,p,"main",target)
    a=normalized(record["closure_sha256"]["candidate"],trial,p,"candidate")
    b=normalized(main_closure,trial,p,"main")
    if probe:
        print(json.dumps({"candidate_only":sorted(set(a)-set(b)),
                          "main_only":sorted(set(b)-set(a)),
                          "content_differences":[k for k in set(a)&set(b) if a[k]!=b[k]]},indent=2))
        return
    assert a==b
    accepted=original.receipt(trial,p,"candidate")
    actual=original.receipt(trial,p,"main")
    assert main_scope(trial,p,accepted,actual)
    for key in ("compile_flags","cxxflags","assembly_flags"):
        assert accepted[key].replace(str(trial.lane/"candidate/project"),"<PROJECT>")==actual[key].replace(str(R),"<PROJECT>")
    record["closure_sha256"]["main"]=main_closure
    record["actual_main_verified"]=True
    record["generated_api_paths_normalized"]=True
    record["resume_helper_sha256"]=sha(__file__)
    record["original_release_helper_sha256"]=sha(H/"next_coverage_release.py")
    save(target/"acceptance.json",record)
    print("RESUMED COVERAGE ACTUAL MAIN PASS",p,flush=True)
