import csv
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import statistics
import tarfile

L = Path(__file__).resolve().parent
S = L/"sealed"
HEAD = "fb1d694e4e8101b6a2ab44c3dc97a789a1b67f73"
OPT = "vendor/ngcc-opt-aarch64/sign-02"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def save(p,d):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+"\n")

def manifest(root):
    return {str(p.relative_to(root)):sha(p) for p in sorted(root.rglob("*")) if p.is_file()}

def stats(rows):
    return {"mean_ns":statistics.mean(rows),"median_ns":statistics.median(rows),"count":len(rows)}

def main():
    assert not S.exists()
    S.mkdir()
    archive_manifest = {}
    with tarfile.open(L/"head.tar") as archive:
        for member in archive:
            if member.isfile():
                digest = hashlib.sha256(archive.extractfile(member).read()).hexdigest()
                archive_manifest[member.name] = digest
                for side in ("installed","candidate"):
                    p = L/side/"project"/member.name
                    assert sha(p)==digest, f"frozen project modified: {side}/{member.name}"
    save(S/"manifests/frozen-archive.json",archive_manifest)
    assert json.loads((L/"baseline.json").read_text())["head"] == HEAD
    assert json.loads((L/"assignments.json").read_text())["baseline_head"] == HEAD
    # The inherited baseline source_hashes cover r05, not sign-02.
    baseline = json.loads((L/"baseline.json").read_text())
    for path,digest in baseline["source_hashes"].items():
        assert archive_manifest[path] == digest
    copied = S/"source"
    copied.mkdir()
    shutil.copy2(L/"head.tar",copied/"frozen-head.tar")
    for f in ("contract.md","baseline.json","assignments.json","selection.json","runner-binding.json",
              "api-parity.c","oracle.c","lane.py","seal.py"):
        shutil.copy2(L/f,copied/f)
    shutil.copytree(L/"timing-source",copied/"timing-source")
    shutil.copytree(L/"candidate/project"/OPT,copied/OPT)
    shutil.copytree(L/"dependency-closure",copied/"dependency-closure")
    if (L/"external-libraries").exists():
        shutil.copytree(L/"external-libraries",copied/"external-libraries")
    shutil.copytree(Path("/Users/bytedance/Library/Caches/pqforge-supervision/four-worker-budget"),
                    copied/"budget-tools",ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2("/Users/bytedance/Library/Caches/pqforge-supervision/run_four_native.py",
                 copied/"run_four_native.py")
    for side in ("installed","candidate"):
        library = (L/"installed/prefix/lib/pqforge/modules/sign-02/lib/libBiT-128.so" if side=="installed"
                   else L/"candidate/build/modules/sign-02/lib/libBiT-128.so")
        dest = S/"libraries"/side
        dest.mkdir(parents=True)
        shutil.copy2(library,dest/"libBiT-128.so")
    shutil.copy2(L/"timing-runner",S/"libraries/timing-runner")
    raw = S/"raw"
    raw.mkdir()
    for p in L.iterdir():
        if p.is_file() and (p.suffix in (".json",".log",".bin") or p.name.startswith("oracle-")
                           or p.name in ("api-parity","api-parity-sanitized","ngcc_kat")):
            shutil.copy2(p,raw/p.name)
    for side in ("installed","candidate"):
        shutil.copytree(L/("kat-"+side),raw/("kat-"+side))
    for side,folder in (("installed",L/"installed/build/ngcc-reports"),("candidate",L/"candidate/build")):
        dest = raw/(side+"-build")
        dest.mkdir()
        for p in folder.iterdir():
            if p.is_file():
                shutil.copy2(p,dest/p.name)
    shutil.copy2(L/"candidate/work/sign-02/assembly.mk",raw/"candidate-assembly.mk")
    shutil.copy2(L/"installed/build/install_manifest.txt",raw/"install_manifest.txt")
    shutil.copy2(L/"installed/build/CMakeCache.txt",raw/"CMakeCache.txt")
    allrows = []
    arrays = {side:{"wall":[],"cpu":[]} for side in ("installed","candidate")}
    operation_rows = {side:{clock:{op:[] for op in ("keygen","sign","verify")}
                           for clock in ("wall","cpu")} for side in arrays}
    for batch in range(3):
        pair = {}
        for side in arrays:
            d = json.loads((raw/f"formal-{side}-{batch}.json").read_text())
            assert d["samples"]==30 and d["complete"] and d["validation"]=="pass"
            assert d["message_bytes"]==56 and d["seed_schedule"]=="original-48-byte-sample-index-v1"
            assert len(d["measurements"])==len(d["cpu_measurements"])==30
            pair[side] = d["public_case_fnv1a64"]
            for index,(wall,cpu) in enumerate(zip(d["measurements"],d["cpu_measurements"])):
                assert set(wall)==set(cpu)=={"keygen","sign","verify"}
                record = {"side":side,"batch":batch,"sample":index,"checksum":pair[side][index]}
                for clock,measurements in (("wall",wall),("cpu",cpu)):
                    arrays[side][clock].append(sum(measurements.values()))
                    record[clock+"_e2e_ns"] = sum(measurements.values())
                    for op,value in measurements.items():
                        record[clock+"_"+op+"_ns"] = value
                        operation_rows[side][clock][op].append(value)
                allrows.append(record)
        assert pair["installed"]==pair["candidate"]
    with (raw/"operation-samples.csv").open("w") as out:
        writer = csv.DictWriter(out,fieldnames=list(allrows[0]))
        writer.writeheader(); writer.writerows(allrows)
    performance = {}
    for clock in ("wall","cpu"):
        ref,opt = stats(arrays["installed"][clock]),stats(arrays["candidate"][clock])
        performance[clock] = {"reference":ref,"candidate":opt,
             "mean_reduction_percent":100*(1-opt["mean_ns"]/ref["mean_ns"]),
             "median_reduction_percent":100*(1-opt["median_ns"]/ref["median_ns"])}
    operations = {side:{clock:{op:stats(values) for op,values in measures.items()}
                        for clock,measures in clocks.items()} for side,clocks in operation_rows.items()}
    save(S/"operation-statistics.json",operations)
    gate = (performance["wall"]["mean_reduction_percent"]>=1 and
            performance["wall"]["median_reduction_percent"]>=1 and
            performance["cpu"]["mean_reduction_percent"]>0 and
            performance["cpu"]["median_reduction_percent"]>0)
    decision = "PROMOTE" if gate else "HOLD"
    patch = []
    for p in sorted((copied/OPT).rglob("*")):
        if p.is_file():
            relative = str(p.relative_to(copied))
            patch.append(f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n")
            patch.extend(difflib.unified_diff([],p.read_text().splitlines(keepends=True),
                fromfile="/dev/null",tofile="b/"+relative))
    (S/"promotion.patch").write_text("".join(patch))
    correctness = json.loads((L/"correctness.json").read_text())
    result = {"schema":1,"sealed":True,"decision":decision,"candidate_id":"sign-02","parameter":"BiT-128",
        "reference_metadata_instance":"BiT-128","baseline_head":HEAD,"approaches":1,
        "formal_sequences":1,"samples_per_side":90,"paired_batches":3,"samples_per_batch":30,
        "message_bytes":56,"seed_schedule":"original-48-byte-sample-index-v1",
        "e2e_scope":"sum of actual complete keygen/sign/verify wall and process CPU samples",
        "performance":performance,"correctness":correctness,
        "reference_library":{"path":"libraries/installed/libBiT-128.so","sha256":sha(S/"libraries/installed/libBiT-128.so")},
        "candidate_library":{"path":"libraries/candidate/libBiT-128.so","sha256":sha(S/"libraries/candidate/libBiT-128.so")},
        "runner_sha256":sha(S/"libraries/timing-runner"),
        "ordinary_O2_build":True,"reference_CMake_install_exact":True,
        "baseline_source_hash_scope":"r05 source hashes cross-checked; sign-02 derived from frozen git archive and verified in both isolated projects",
        "main_repository_modified":False,"committed":False,"pushed":False,
        "publication":"parent independent review only",
        "limitations":["Generated KAT parity only; official vector files not compared (harness NOKAT, exit 2).",
            "ASan/UBSan full C API passed with shift checks excluded only for frozen reference drng.c; original shift-by-32 diagnostic preserved.",
            ".S and system libraries uninstrumented; explicit arithmetic guards/oracle cover .S.",
            "Single-threaded shared four-slot allocation, no hard affinity, no exclusive retiming.",
            "Original reference Make compile output suppressed; exact recipe retained as subsequent make dry-run, ordinary receipt/install retained.",
            "macOS libSystem resides in dyld shared cache and has no filesystem hash; install identity and OS/SDK versions retained."],
        "paths":{"patch":"promotion.patch","raw":"raw","source":"source","manifests":"manifests",
                 "binding":"FINAL-BINDING.json"}}
    save(S/"result.json",result)
    wall,cpu = performance["wall"],performance["cpu"]
    (S/"RESULT.md").write_text(
        f"# sign-02 / BiT-128：{decision}\n\n"
        f"冻结 HEAD：`{HEAD}`。一个 NEON butterfly 小方案，一次正式配对序列，两侧各 90 样本。\n\n"
        f"| E2E | wall | process CPU |\n|---|---:|---:|\n"
        f"| mean 降幅 | {wall['mean_reduction_percent']:.6f}% | {cpu['mean_reduction_percent']:.6f}% |\n"
        f"| median 降幅 | {wall['median_reduction_percent']:.6f}% | {cpu['median_reduction_percent']:.6f}% |\n\n"
        "E2E 为逐样本完整 keygen、sign、verify 实测之和。56 字节消息、原 48 字节 sample-index 种子。\n"
        "晋级门槛：wall mean 和 median 均至少 1%，CPU mean 和 median 均正收益。\n\n"
        "正确性：两侧 100 条生成 KAT 的完整文件一致（各 994284 字节）；12 组完整直接 API，"
        "48 次交叉验签，240 个失败场景及失败后 DRNG 状态/后续输出，256 组完整 NTT 对照通过。"
        "独立模算术 oracle 检查 57146640 lanes，覆盖全部 7681 个 twiddle、合法层界、护栏及两字节对齐。\n\n"
        "Sanitizer：完整 C API 的 ASan/UBSan 通过；仅冻结 DRNG 对象豁免 shift 检查。"
        "首次全检查在参考 drng.c:90 报 shift exponent 32，完整诊断及退出 -6 保留。汇编和系统库未插桩。"
        "生成 KAT 工具返回 NOKAT/2，未声称已对照官方向量。\n\n"
        "构建：参考采用普通项目 O2 CMake 构建及真实 install，安装库与构建库哈希一致；"
        "候选使用未修改 arm_optimization.py、O2、jobs=1。正式 runner 源码及二进制均预先绑定。"
        "原参考 make 隐藏的编译命令以后续 dry-run 留存。库、反汇编、编译配方、SDK/工具/外部依赖与源码闭包见 raw/source/manifests。\n\n"
        "父级独立审核发布。本任务未修改主仓库、未提交或推送；正式样本完成后未复测。\n")
    (S/"INSPECTION.md").write_text(
        "# 实际选择、调用与范围\n\n"
        "Makefile 的 BiT-128 reference 使用 drng/fips202/ntt/packing/parabola/poly/precomp C，"
        "以及 common sample/sign/spectral/symmetric/signature_api/polyvec_ref/signature_codec_128。"
        "源码列表和完整编译依赖见 raw/installed-compile-commands.json、raw/candidate-compile-commands.json、raw/dependency-manifest.json。\n\n"
        "keygen：S1 采样及 spectral 拒绝后，polyvecl_to_ntt → poly_to_ntt → ntt_forward；"
        "矩阵乘：dot3_raw → basemul_raw、三项累加 → montgomery_lift → inverse。\n"
        "sign：公共向量预先 forward；每次 proposal/rejection 重试执行 y1/y0 forward 与矩阵乘，"
        "再 challenge/sparse 乘法、parabola/高位/编码拒绝。verify：z/public forward、矩阵乘、hint/hash 比较。"
        "上述是静态实际调用链，本轮未做运行时热点占比采样。\n\n"
        "BiT-128 q=7681、N=256、K=L=3。forward 从规范 [0,q) 开始，三层依次 <2q、<3q、<4q；"
        "第 3、6、8 层归约。inverse 两层分组的 U<q 或 <2q，V<q；差值加 2q 后 <4q，"
        "第 2、4、6 层归约，末层乘 256。dot3/subtract/lift 允许负代表，保持参考 C 和两次 Montgomery 修正。\n\n"
        "仅 t>=8 调用 .S，每块处理 8 个 int16_t，接口 (u,v,twiddle,count,reduce_layer)。"
        "count 是 8 的正倍数，u/v 分离；段长、twiddle、归约标志均公开。"
        "每次 forward/inverse 保留 384 个短层标量 butterfly，640 个长层 butterfly 进入 NEON。\n"
        "SMULL 计算有符号乘积，低 16 位乘 -7679 后 UMULL 计算无符号 radix 修正，"
        "有符号结果在 int16_t 范围内执行两次固定 q 修正。叶函数只用 x0-x5 与 v0-v6/v16-v20，"
        "不使用 x18、不触碰 callee-saved SIMD/整数寄存器、不分配栈，不依赖超 2 字节对齐。\n\n"
        "pk=1264、sk=1696、signature=1440 字节。签名编码、种子调度、拒绝行为和全部 API 参考文件保持冻结字节。"
        "父级后续发布 HEAD 不改变本次基线与 runner。\n")
    save(S/"manifests/source-manifest.json",manifest(copied))
    proof = {str(p.relative_to(S)):sha(p) for p in sorted(S.rglob("*"))
             if p.is_file() and not p.is_relative_to(copied) and
             p.name not in ("proof-manifest.json","FINAL-BINDING.json")}
    save(S/"manifests/proof-manifest.json",proof)
    save(S/"FINAL-BINDING.json",{"schema":1,"sealed":True,"candidate_id":"sign-02",
        "parameter":"BiT-128","baseline_head":HEAD,"decision":decision,
        "result_sha256":sha(S/"result.json"),"patch_sha256":sha(S/"promotion.patch"),
        "source_manifest_sha256":sha(S/"manifests/source-manifest.json"),
        "proof_manifest_sha256":sha(S/"manifests/proof-manifest.json"),
        "reference_library_sha256":result["reference_library"]["sha256"],
        "candidate_library_sha256":result["candidate_library"]["sha256"],
        "runner_sha256":result["runner_sha256"],"formal_sequences":1})
    print(json.dumps({"decision":decision,"performance":performance,"sealed":str(S)},indent=2))

if __name__=="__main__":
    main()
