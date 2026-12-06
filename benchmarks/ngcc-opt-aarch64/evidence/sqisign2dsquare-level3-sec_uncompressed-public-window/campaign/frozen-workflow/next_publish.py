"""Publish only fully verified new parameter trials, preserving table prefix."""
import csv
import fcntl
import io
import json
from pathlib import Path
import re
import sys
from next_pair import H, R, paths, libraries, sha, save, evidence_folder, selected_config_equal
from next_parameter_descriptor import merge, published_profile, published_compiled_source
sys.path.insert(0,str(H.parent / "breadth-r04"))
from publish import Archive, encode, digest, archivable, nonbinary

def publish(name):
    # Different algorithm families share the same final table and index.
    with (H.parent/"main-publication.lock").open("a+b") as lease:
        fcntl.flock(lease,fcntl.LOCK_EX)
        return _publish(name)

def _publish(name):
    identity, parameter, lane = paths(name)
    project_single = name=="phoenix384f" and lane.name.endswith("r25")
    compact = name.startswith("phoenix") and lane.name.endswith("r26")
    theta = name.startswith("phoenix") and lane.name.endswith(("r28","r34"))
    threeway = compact or theta or (name.startswith("phoenix") and lane.name.endswith("r43")) or name.startswith(("cedrus","alpha","pike","resolved"))
    disabled_profiles=[]
    if compact:
        for profile in ("Phoenix-SHAKE-128f","Phoenix-SHAKE-192f"):
            _,_,peer_lane=paths("phoenix"+profile.removeprefix("Phoenix-SHAKE-"))
            decision=json.loads((peer_lane/"timing-review.json").read_text())["decision"]
            if decision=="HOLD": disabled_profiles.append(profile)
    if name.startswith("phoenix"):
        profiles = json.loads((lane/"source-preservation.json").read_text()).get(
            "promotion_requires_profiles",
            ["Phoenix-SHAKE-128f","Phoenix-SHAKE-192f","Phoenix-SHAKE-384f"])
        if project_single: profiles=[parameter]
        if compact: profiles=[p for p in profiles if p not in disabled_profiles]
        for profile in profiles:
            peer = "phoenix"+profile.removeprefix("Phoenix-SHAKE-")
            _, _, peer_lane = paths(peer)
            assert sha(peer_lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19/implementation.json")==sha(lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19/implementation.json")
            assert sha(peer_lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S")==sha(lane/"candidate/project/vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S")
            assert json.loads((peer_lane/"timing-review.json").read_text())["decision"]=="PROMOTE"
            for gate in ("parent-verification.json","reference-flags-parity.json","kat-parity.json","api-candidate-bound.json","api-parent-bound.json"):
                assert json.loads((peer_lane/gate).read_text())["status"]=="PASS"
            if compact or theta: assert json.loads((peer_lane/"current-baseline-verification.json").read_text())["status"]=="PASS"
    review = json.loads((lane / "timing-review.json").read_text())
    assert review["decision"]=="PROMOTE"
    for file in ("parent-verification.json","reference-flags-parity.json","kat-parity.json","api-candidate-bound.json","api-parent-bound.json"):
        assert json.loads((lane / file).read_text())["status"]=="PASS"
    if threeway:
        assert json.loads((lane/"current-baseline-verification.json").read_text())["status"]=="PASS"
    for rel,d in json.loads((lane / "frozen-inputs.json").read_text())["sources"].items():
        assert sha(lane / rel)==d
    root = lane / "candidate/project"
    baseline = lane / "installed/project"
    base = root / "vendor/ngcc-opt-aarch64" / identity
    projection = None
    descriptor_rel=f"vendor/ngcc-opt-aarch64/{identity}/implementation.json"
    peer_sources={}
    if name.startswith(("cedrus","alpha","pike","resolved")):
        accepted_descriptor=json.loads((base/"implementation.json").read_text())
        baseline_descriptor=json.loads((baseline/descriptor_rel).read_text())
        current_descriptor=json.loads((R/descriptor_rel).read_text())
        merged_descriptor,preserved=merge(accepted_descriptor,baseline_descriptor,current_descriptor,parameter)
        if (R/descriptor_rel).read_bytes()!=(baseline/descriptor_rel).read_bytes():
            origins={p:published_profile(R,identity,p,current_descriptor["overrides"][p]) for p in preserved}
            projection=dict(status="PASS",selected_profile=parameter,
                preserved_other_profiles=preserved,other_profile_publications=origins,
                selected_profile_entry_equal=True,all_global_configuration_equal=True,
                accepted_config_sha256=sha(base/"implementation.json"),
                current_config_sha256=sha(R/descriptor_rel),published_config=merged_descriptor,
                note="Only the selected override changes; preserve disjoint profiles from verified parent publications. Actual-workspace compiled dependencies and full API must match the accepted selected profile.")
        for p in (R/"vendor/ngcc-opt-aarch64"/identity).rglob("*"):
            if not p.is_file() or (base/p.relative_to(R/"vendor/ngcc-opt-aarch64"/identity)).exists():
                continue
            rel=str(p.relative_to(R))
            assert p.suffix in (".c",".h")
            peer_sources[rel]=dict(sha256=sha(p),
                publication=published_compiled_source(R,identity,parameter,rel,sha(p)),
                absent_from_frozen_trial=True)
    if compact and disabled_profiles:
        accepted_config=json.loads((base/"implementation.json").read_text())
        baseline_config=json.loads((baseline/"vendor/ngcc-opt-aarch64"/identity/"implementation.json").read_text())
        published_config=json.loads(json.dumps(accepted_config))
        for profile in disabled_profiles:
            published_config["overrides"][profile]=baseline_config["overrides"][profile]
        assert set(selected_config_equal(accepted_config,published_config,parameter))==set(disabled_profiles)
        projection=dict(status="PASS",selected_profile=parameter,disabled_trial_profiles=disabled_profiles,
            selected_profile_entry_equal=True,all_global_configuration_equal=True,
            accepted_config_sha256=sha(base/"implementation.json"),published_config=published_config,
            note="Preserve baseline overrides for rejected trial profiles. Both previously accepted 256f and 384f pass same-batch current-versus-candidate timing and correctness gates before changing shared assembly.")
    if project_single:
        accepted_config=json.loads((base/"implementation.json").read_text())
        published_config=json.loads((baseline/"vendor/ngcc-opt-aarch64"/identity/"implementation.json").read_text())
        published_config["overrides"][parameter]=accepted_config["overrides"][parameter]
        disabled=selected_config_equal(accepted_config,published_config,parameter)
        assert set(disabled)=={"Phoenix-SHAKE-128f","Phoenix-SHAKE-192f"}
        for profile in disabled:
            _, _, rejected_lane=paths("phoenix"+profile.removeprefix("Phoenix-SHAKE-"))
            assert json.loads((rejected_lane/"timing-review.json").read_text())["decision"]=="HOLD"
        projection=dict(status="PASS",selected_profile=parameter,disabled_trial_profiles=disabled,
            selected_profile_entry_equal=True,all_global_configuration_equal=True,
            accepted_config_sha256=sha(base/"implementation.json"),
            published_config=published_config,
            note="Only the accepted profile override is copied into the baseline descriptor. Other two trial overrides are disabled; they are not compiled in this profile. Actual workspace compiler closure and full API replay are required.")
    changes = {}
    unrelated = {}
    compiled_dependencies = set(json.loads((lane / "dependency-closure.json").read_text()))
    for p in base.rglob("*"):
        if not p.is_file(): continue
        rel = p.relative_to(root)
        old = baseline / rel
        if not old.exists() or old.read_bytes()!=p.read_bytes():
            target = R / rel
            promoted_bytes = (json.dumps(projection["published_config"],indent=2)+"\n").encode() if projection and p.name=="implementation.json" else p.read_bytes()
            already_shared = (
                ((name.startswith("feilian") and lane.name.endswith("r23")
                  and str(p.relative_to(base))=="asm/permutation.S")
                 or (name.startswith("phoenix") and str(p.relative_to(base))=="implementation.json")
                 or (name.startswith("phoenix") and lane.name.endswith(("r26","r28","r34"))
                     and str(p.relative_to(base))=="asm/keccak.S"))
                and target.exists() and target.read_bytes()==promoted_bytes)
            projected_descriptor=(name.startswith(("cedrus","alpha","pike","resolved")) and p.name=="implementation.json" and projection is not None)
            if projected_descriptor:
                assert sha(target)==projection["current_config_sha256"]
            assert projected_descriptor or already_shared or (old.exists() and target.read_bytes()==old.read_bytes()) or (not old.exists() and not target.exists())
            changes[str(rel)] = promoted_bytes
        else:
            if (R / rel).read_bytes()!=p.read_bytes():
                assert str(p.resolve()) not in compiled_dependencies
                if name.startswith(("cedrus","alpha","pike","resolved")) and p.name=="implementation.json":
                    assert projection is not None
                    assert json.loads((R/rel).read_text())==projection["published_config"]
                    unrelated[str(rel)]=dict(trial_sha256=sha(p),workspace_sha256=sha(R/rel),
                        not_a_compiled_dependency=True,preserved_other_profiles=projection["preserved_other_profiles"])
                    continue
                assert p.suffix in (".c",".h")
                published = []
                for receipt in (R/"benchmarks/ngcc-opt-aarch64/evidence").glob("*/campaign/publication-receipt.json"):
                    published.append(json.loads(receipt.read_text()).get("source_changes",{}))
                for receipt in (R/"benchmarks/ngcc-opt-aarch64/evidence").glob("*/publication.json"):
                    published.append(json.loads(receipt.read_text()).get("accepted_source_inputs_sha256",{}))
                assert any(record.get(str(rel))==sha(R/rel) for record in published),str(rel)
                unrelated[str(rel)]=dict(trial_sha256=sha(p),workspace_sha256=sha(R/rel),not_a_compiled_dependency=True)
    replacing = name.startswith(("mofang","llh","feilian","phoenix","cedrus","alpha","pike","resolved"))
    assert len(changes)>=(0 if replacing else 2 if name.startswith("thunderxof") else 3)
    table = R / "benchmarks/ngcc-opt-aarch64/comparison.csv"
    before = table.read_bytes()
    reader = csv.DictReader(io.StringIO(before.decode()))
    fields, old = reader.fieldnames, list(reader)
    replaced = [r for r in old if r["candidate_id"]==identity and r["parameter"]==parameter]
    assert len(replaced)==(4 if name.startswith(("phoenix","cedrus","alpha","pike","resolved")) else 2) if replacing else not replaced
    archive = Archive()
    if projection: archive.files["campaign/descriptor-projection.json"]=encode(projection)
    if peer_sources:
        archive.files["campaign/added-peer-sources.json"]=encode(peer_sources)
        for rel,record in peer_sources.items():
            archive.copy(R/rel,"peer/source/"+rel,record["sha256"])
    if replacing:
        archive.files["previous/table-rows.json"] = encode(replaced)
        for p in (baseline / "vendor/ngcc-opt-aarch64" / identity).rglob("*"):
            if p.is_file():
                if nonbinary(p): archive.copy(p,"previous/source/"+str(p.relative_to(baseline)))
                else: archive.cache_only[str(p)] = sha(p)
    for p in lane.iterdir():
        if p.is_file() and archivable(p) and nonbinary(p): archive.copy(p,"campaign/"+p.name)
    if (lane/"api-harness-initial").exists():
        archive.tree(lane/"api-harness-initial","campaign/api-harness-initial",full=True)
    if (lane/"initial-current-oracle").exists():
        archive.tree(lane/"initial-current-oracle","campaign/initial-current-oracle",full=True)
    if (lane/"scheduler-interrupted").exists():
        archive.tree(lane/"scheduler-interrupted","campaign/scheduler-interrupted",full=True)
    if (lane/"initial-shape-attempt").exists():
        archive.tree(lane/"initial-shape-attempt","campaign/initial-shape-attempt",full=True)
    if (lane/"workflow").exists():
        workflow_hashes=json.loads((lane/"workflow-sha256.json").read_text())
        for filename,digest_value in workflow_hashes.items():
            assert sha(lane/"workflow"/filename)==digest_value
        archive.tree(lane/"workflow","campaign/frozen-workflow",full=True)
    for side in ("installed","candidate"):
        archive.tree(lane / ("kat-"+side),"generated-kat/"+side,full=True)
    for side in (("candidate","parent","current") if threeway else ("candidate","parent")):
        receipt = lane / side / "build" / f"{identity}.build.json"
        d = json.loads(receipt.read_text())
        archive.copy(receipt,side+"/build.json")
        archive.copy(lane / side / "build" / f"{identity}.build.log",side+"/build.log")
        for rel,value in d["inputs_sha256"].items():
            archive.copy(Path(d["source_snapshot"])/rel,side+"/source/"+rel,value)
    for file in ("dependency-closure.json","reference-dependency-closure.json"):
        for path,value in json.loads((lane / file).read_text()).items():
            p = Path(path)
            prefix = Path("/Users/bytedance")
            rel = "source-closure/" + (str(p.relative_to(prefix)) if p.is_relative_to(prefix) else str(p).lstrip("/"))
            archive.copy(p,rel,value)
    for p,d in review["raw_sha256"].items(): archive.copy(Path(p),"raw/"+Path(p).name,d)
    parent = dict(review,parent_source_gate="PASS",parent_evidence_gate="PASS",
        parent_correctness_gate="PASS",parent_timing_gate="PASS",
        libraries=dict(zip(("installed","candidate"),[dict(path=str(p),sha256=sha(p)) for p in libraries(name)])))
    archive.files["parent-review.json"] = encode(parent)
    for p in H.glob("next_*.py"): archive.copy(p,"tools/"+p.name)
    for p in (H.parent / "four-worker-budget/budget.py",H.parent / "four-worker-budget/sitecustomize.py",H.parent / "run_four_native.py"):
        archive.copy(p,"tools/budget/"+p.name)
    for p in libraries(name):
        archive.cache_only[str(p)]=sha(p)
    if threeway:
        current_lib=lane/"current/build/modules"/identity/"lib"/f"lib{parameter}.so"
        archive.cache_only[str(current_lib)]=sha(current_lib)
    for p in (lane / "timing-runner",lane / "installed/cmake/lib/libpqforge.0.2.0.dylib"):
        archive.cache_only[str(p)]=sha(p)
    archive.tree(lane / "installed/project/tools","runner-source/tools",full=True)
    archive.tree(lane / "installed/project/src/core","runner-source/core",full=True)
    category, algorithm, folder = (replaced[0]["category"],replaced[0]["algorithm"],parameter.lower()) if replacing else ("hash","Thunder",parameter.lower()) if name.startswith("thunderxof") else ("kem","YuanYang.KEM","yuanyang-2048") if name=="yuanyang2048" else ("sign","TSUOV","tsuov-512")
    folder = evidence_folder(name)
    ops = ("hash",) if category=="hash" else ("keygen","encaps","decaps") if category=="kem" else ("keygen","sign","verify")
    rows = []
    for op in (*ops,"end_to_end"):
        row = dict.fromkeys(fields,"")
        row.update(category=category,candidate_id=identity,algorithm=algorithm,parameter=parameter,
            backend="AArch64_Assembly",api="reference",operation=op,samples="90")
        stat = review["statistics"]["wall"]["candidate"][op]
        for key in ("mean_us","median_us","p95_us","stdev_us","min_us","max_us"):
            row[key]=f"{stat[key]:.6f}"
        rows.append(row)
    stream = io.StringIO(newline="")
    csv.DictWriter(stream,fieldnames=fields,lineterminator="\n").writerows(rows)
    if replacing:
        replacements = {r["operation"]:r for r in rows}
        allrows = [replacements[r["operation"]] if r in replaced else r for r in old]
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream,fieldnames=fields,lineterminator="\n")
        writer.writeheader(); writer.writerows(allrows)
        after = stream.getvalue().encode()
        assert [r for r in allrows if not (r["candidate_id"]==identity and r["parameter"]==parameter)] == [r for r in old if r not in replaced]
    else:
        after = before + stream.getvalue().encode()
    publication = dict(candidate_id=identity,parameter=parameter,decision="PROMOTE",rows=rows,
        statistics=review["statistics"],source_table_sha256=digest(before),
        published_table_sha256=digest(after),preserved_rows=len(old)-len(replaced),replaced_rows=replaced,cache_only_identities=archive.cache_only,
        comparison_scope="参考实现→当前优化实现（同批测量）",
        accepted_source_inputs_sha256=json.loads((lane / "candidate/build" / f"{identity}.build.json").read_text())["inputs_sha256"],
        unrelated_published_parameter_sources=unrelated)
    if peer_sources: publication["added_peer_sources"]=peer_sources
    if threeway:
        publication["incremental_comparison_scope"]="冻结的已优化实现→新优化实现（同批测量，3×30样本）"
        publication["current_baseline_verification"]=json.loads((lane/"current-baseline-verification.json").read_text())
    if projection: publication["descriptor_projection"]=projection
    archive.files["publication.json"]=encode(publication)
    wall = review["statistics"]["wall"]["e2e_reduction_percent"]
    correctness = "完整输出与随机数状态对比" if category=="hash" else "完整密钥、签名与随机数状态对比" if category=="sign" else "完整密钥与随机数状态对比"
    kat_records = json.loads((lane/"kat-parity.json").read_text())["records_per_side"]
    verification_limits = ("生成 KAT 的完整文件逐字节一致；未声称与官方向量一致。独立 Python 整数模型与普通动态库未作 sanitizer 声明；边界、别名和 ABI 另行验证。\n"
        if name.startswith(("cedrus","alpha","pike","resolved")) else
        "生成 KAT 的完整文件逐字节一致；未声称与官方向量一致。ASan/UBSan覆盖试验中的C验证程序；汇编另以边界和ABI测试验证。\n")
    optimization_details = ""
    if name in ("resolved160s","resolved256s"):
        optimization_details = ("在所选小签名参数中复用已有 PMULL 有限域运算与 AES 指令实现；"
            "PRG 四通道共享扩展密钥，TCCR 保留原始两块构造与前馈。"
            "逐参数使用原始头文件，保留原有 SM3、随机数、密钥及签名编码。\n\n")
    elif name in ("pike2","pike3"):
        optimization_details = ("在对应参数等级复用已有融合有限域实现，使 Fp2 运算直接调用生成的模运算；"
            "批量求逆在 Fp 中累计范数并回代。保留原始基数、Montgomery 运算链、有限域 ABI 和已采用的 SM3 路径。\n\n")
    elif name in ("cedrus512f","cedrus512s") and lane.name.endswith(("r72","r73")):
        optimization_details = ("四条活跃 WOTS 链复用地址的消息字布局与叶节点种子前缀；"
            "每轮更新哈希地址字节与链值。公开批量接口、PRF 和部分链路径保持原有实现。\n\n")
    elif name in ("cedrus384f","cedrus384s") and lane.name.endswith(("r70","r71")):
        optimization_details = ("四条活跃 WOTS 链复用叶节点固定前缀与地址后半部分的消息字布局；"
            "每轮更新哈希地址字节与链值。公开批量接口、PRF 和部分链路径保持原有实现。\n\n")
    elif (name=="cedrus160f" and lane.name.endswith("r58")) or (name=="cedrus160s" and lane.name.endswith("r61")) or (name in ("cedrus256f","cedrus256s") and lane.name.endswith(("r66","r67"))):
        optimization_details = ("在四条 WOTS 链同时活跃时复用公开种子与地址的消息字布局；"
            "每轮只更新哈希地址字节与链值，减少重复构造消息块的开销。"
            "公开批量接口、PRF 和部分链调度保持原有实现。\n\n")
    elif name in ("alpha160f","alpha160s","alpha256f","alpha256s","alpha384f","alpha384s","alpha512f","alpha512s") and lane.name.endswith(("r59","r60","r62","r63","r64","r65","r68","r69")):
        optimization_details = (("四条活跃 WOTS 链复用地址的消息字布局与叶节点种子前缀；" if name in ("alpha384f","alpha384s","alpha512f","alpha512s") else "四条活跃 WOTS 链复用公开种子与地址的消息字布局；")+
            "每轮更新哈希地址字节与链值。公开批量接口、PRF 和部分链路径保持原有实现。\n\n")
    elif name in ("alpha512f","alpha512s"):
        optimization_details = ("每个 WOTS 叶节点复用秘密种子与公开种子的完整 64 字节 SM3 前缀状态；"
            "随后批量处理各链独立的地址与链值，并将计数器 1、2 分配到四通道。"
            "两条、三条活跃链先在本地补齐输入通道，仅复制活跃输出；单条链继续使用标量路径。\n\n")
    elif name=="cedrus512f":
        optimization_details = ("保留现有四链路径和每个叶节点的公开种子前缀状态；"
            "两条、三条活跃链使用本地补齐的四通道输入，并跳过无用的计数器对。"
            "仅复制活跃输出，单条链继续使用标量路径。\n\n")
    elif name=="cedrus512s":
        optimization_details = ("最后一条 WOTS 链复用叶节点已经准备的公开种子前缀状态；"
            "固定地址与链值块压缩一次后批量生成计数器 1、2 的摘要，减少重复种子压缩和临时堆缓冲。"
            "其他批量路径与已有 FORS 优化保持原有实现。\n\n")
    elif name in ("cedrus384s","alpha384s") and lane.name.endswith(("r52","r53")):
        optimization_details = ("在已复用叶节点固定前缀的实现上，两条、三条活跃链采用本地补齐的四通道输入；"
            "仅计算所需计数器对并复制活跃输出，保留单条链的标量路径。\n\n")
    archive.files["README.md"]=(f"# {parameter} AArch64 优化证据\n\n完整 API 耗时均值降低 {wall['mean']:.6f}%，中位数降低 {wall['median']:.6f}%；每侧 30×3，共90样本。\n\n"
        +optimization_details+
        f"独立普通 O2 重建、{correctness}、整数模型、{kat_records}组生成 KAT、汇编 ABI 检查均通过。\n\n"
        "[原始样本](raw/) · [验收与统计](parent-review.json) · [重建核验](campaign/parent-verification.json)\n\n"
        +verification_limits).encode()
    archive.files["artifact-origins.json"]=encode(archive.origins)
    archive.files["manifest.json"]=encode({rel:digest(data) for rel,data in archive.files.items()})
    dest = table.parent / "evidence" / folder
    assert not dest.exists()
    index = table.parent / "README.md"
    old_index = index.read_text()
    allrows = allrows if replacing else old+rows
    counts = len({r["candidate_id"] for r in allrows}),len({(r["candidate_id"],r["parameter"]) for r in allrows}),len(allrows)
    updated,n = re.subn(r"当前包含 \d+ 个候选、\d+ 个参数、\d+ 行操作统计。",
        f"当前包含 {counts[0]} 个候选、{counts[1]} 个参数、{counts[2]} 行操作统计。",old_index)
    assert n==1 and table.read_bytes()==before
    for rel,data in archive.files.items():
        p = dest / rel
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f: f.write(data)
    for rel,data in changes.items():
        p = R / rel
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(data)
    table.write_bytes(after)
    index.write_text(updated+f"\n\n[{parameter} 优化证据](evidence/{folder}/README.md)。\n")
    for rel,value in json.loads((dest / "manifest.json").read_text()).items(): assert sha(dest / rel)==value
    assert table.read_bytes()==after
    save(lane / "publication-receipt.json",dict(status="PASS",added_rows=0 if replacing else len(rows),replaced_rows=len(replaced),total_rows=counts[2],parameters=counts[1],
        evidence_files=len(archive.files),published_table_sha256=sha(table),source_changes={p:digest(v) for p,v in changes.items()}))
    print(json.dumps(dict(name=name,status="PASS",added_rows=0 if replacing else len(rows),replaced_rows=len(replaced),total_rows=counts[2],parameters=counts[1],evidence_files=len(archive.files))))

if __name__ == "__main__":
    publish(sys.argv[1])
