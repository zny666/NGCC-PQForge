"""Immutable HOLD evidence and overlay-only patch."""
import difflib
import hashlib
import json
from pathlib import Path
import re
import shlex
import shutil
from lane import L, S, HEAD, ID, PARAM, base, lib, ref, sha, save


def load(p):
    return json.loads(p.read_text())


sources = {}


def snapshot(p):
    p = p.resolve(strict=True)
    relative = str(p.relative_to(L)) if p.is_relative_to(L) else "external/" + str(p).lstrip("/")
    dest = L / "proof-source" / relative
    dest.parent.mkdir(parents=True, exist_ok=True)
    digest = sha(p)
    if not dest.exists() or sha(dest) != digest:
        shutil.copy2(p, dest)
    assert sha(dest) == digest
    sources[str(p)] = {"sha256": digest, "snapshot": str(dest.relative_to(L))}
    return str(p)


preparation = load(L / "preparation.json")
assert preparation["head"] == HEAD and preparation["archive_sha256"] == sha(L / "head.tar")
baseline = load(L / "baseline.json")
reference_checks = 0
for relative, digest in baseline["source_hashes"].items():
    if relative.startswith(("vendor/ngcc/kem-30/", "vendor/ngcc/api/")):
        for side in ("installed", "candidate"):
            p = L / side / "project" / relative
            assert sha(p) == digest, relative
            reference_checks += 1
receipt = load(L / "candidate/build/kem-30.build.json")
assert receipt["build_exit"] == 0 and receipt["parameters"] == [PARAM]
for relative, digest in receipt["inputs_sha256"].items():
    assert sha(L / "candidate/project" / relative) == digest
for side in ("installed", "candidate"):
    root = L / side / "project"
    for p in ref(side).iterdir():
        if p.is_file() and p.suffix in (".c", ".h"):
            snapshot(p)
    for p in (root / "tools").rglob("*"):
        if p.is_file() and p.suffix in (".py", ".c", ".h", ".mk"):
            snapshot(p)
    for directory in ("include", "src", "cmake"):
        for p in (root / directory).rglob("*"):
            if p.is_file():
                snapshot(p)
    for name in ("CMakeLists.txt", "vendor/ngcc/kem-30/Makefile", "vendor/ngcc/upstream.json",
                 "metadata/ngcc/candidates.json"):
        snapshot(root / name)
    for p in (L / side / "work/api").iterdir():
        if p.is_file():
            snapshot(p)
    for name in ("Makefile", "assembly.mk", ".pqf-source-query.mk"):
        p = L / side / "work/kem-30" / name
        if p.exists(): snapshot(p)
    for p in ref(side).iterdir():
        if p.is_file() and p.suffix in (".c", ".h"):
            assert p.read_bytes() == (ref("installed") / p.name).read_bytes()

patch = ""
for p in sorted(base().rglob("*")):
    if not p.is_file(): continue
    snapshot(p)
    relative = str(p.relative_to(L / "candidate/project"))
    text = p.read_text()
    assert p.read_bytes() == (L / "overlay" / p.relative_to(base())).read_bytes()
    patch += f"diff --git a/{relative} b/{relative}\nnew file mode 100644\n"
    patch += "".join(difflib.unified_diff([], text.splitlines(keepends=True),
        fromfile="/dev/null", tofile="b/" + relative))
(L / "promotion.patch").write_text(patch)

dependencies = []
for name in ("dependency-index.json", "dependency-index-tests.json"):
    for item in load(L / name):
        words = shlex.split((L / (item["receipt"] + ".stdout")).read_text().replace("\\\n", " "))
        assert words.pop(0) == "proof:"
        item["dependencies"] = [snapshot(Path(item["cwd"]) / word) for word in words if word != "proof:"]
        dependencies.append(item)
origin = L.parent / "cedrusc-fors-c11-prefix-timing/runs/parent-c11-prefix-timing-01"
assert sha(origin / "harness/timing-runner") == sha(L / "timing-runner") == preparation["runner_sha256"]
for relative, digest in preparation["runner_sources"].items():
    assert sha(L / relative) == digest
for p in (L / "timing-source").rglob("*"):
    if p.is_file(): snapshot(p)
for p in (L / "runner-provenance").glob("*.d"):
    words = shlex.split(p.read_text().replace("\\\n", " "))
    assert words.pop(0).endswith(":")
    for word in words: snapshot(Path(word))
snapshot(origin / "prepared-source/support.c")
for p in L.iterdir():
    if p.suffix in (".py", ".c", ".S"): snapshot(p)
for p in (S / "four-worker-budget/budget.py", S / "four-worker-budget/sitecustomize.py",
          S / "run_four_native.py"):
    snapshot(p)

kat = L / "kat-installed/KAT_KEM_POLARLAC-Light.txt"
assert kat.read_bytes() == (L / "kat-candidate" / kat.name).read_bytes()
records = kat.read_text().count("Count = ")
assert records == 100
save(L / "kat-parity.json", {"status": "PASS", "records_per_side": records, "bytes": kat.stat().st_size,
    "sha256": sha(kat), "exact_full_file_equal": True, "official_vectors_checked": False,
    "harness_exits": [2, 2], "NOKAT": "Generated KAT comparison only; no official submitted vectors compared."})
api = load(L / "api-parity.json")
assert api["status"] == "PASS"
full = load(L / "api-full-records.json")
checksums = []
for item in full:
    value = 14695981039346656037
    for buf in (bytes.fromhex(item["pk"]), bytes(range(56)), b"", bytes.fromhex(item["ct"])):
        for byte in len(buf).to_bytes(8, "little") + buf:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
    checksums.append(f"{value:016x}")
for side in ("installed", "candidate"):
    for b in range(3):
        assert load(L / f"formal-{side}-{b}.json")["public_case_fnv1a64"] == checksums
save(L / "formal-full-binding.json", {"status": "PASS", "seed_cases": 30,
    "public_checksums": checksums, "all_pk_sk_ct_ss_and_drng": "api-full-records.json",
    "pk_bytes": 530, "sk_bytes": 1570, "ct_bytes": 608, "ss_bytes": 16,
    "DRNG_bytes": 165, "same_seed_schedule_as_runner": True})
for suffix in ("", "-sanitized"):
    assert (L / ("oracle-run" + suffix + ".stdout")).read_text().strip() == (
        "PASS polynomial_cases=8192 butterfly_cases=294912 main_completed=1")
for side in ("installed", "candidate"):
    assert "PASS calls=2000" in (L / ("abi-" + side + ".stdout")).read_text()

tools = {}
for name in ("/usr/bin/clang", "/Library/Developer/CommandLineTools/usr/bin/clang",
    "/Library/Developer/CommandLineTools/usr/bin/ld", "/opt/homebrew/bin/python3.12",
    "/Users/bytedance/Library/Caches/pqforge/author-cmake-venv/lib/python3.9/site-packages/cmake/data/bin/cmake",
    "/opt/homebrew/opt/openssl@3/lib/libcrypto.3.dylib",
    "/Library/Developer/CommandLineTools/usr/lib/clang/21/lib/darwin/libclang_rt.asan_osx_dynamic.dylib"):
    p = Path(name).resolve(strict=True)
    tools[name] = {"resolved": str(p), "sha256": sha(p)}
libraries = {side: {"path": str(lib(side)), "sha256": sha(lib(side)),
    "actual_backend": "Reference_Implementation" if side == "installed" else "AArch64_Assembly",
    "physical_parameter": PARAM, "observed_instance": PARAM} for side in ("installed", "candidate")}
assert sha(lib("installed")) == load(L / "reference-install.json")["module_sha256"]
builds = {side: {"receipt": f"{side}/build/" + ("build.json" if side == "installed" else "kem-30.build.json"),
    "make_compile_link_argv": [shlex.split(line) for line in (L / side / "build/kem-30.build.log").read_text().splitlines()
                             if line.startswith("clang ")],
    "cwd": str(L / side / "work/kem-30")} for side in ("installed", "candidate")}
assembly = (base() / "asm/butterfly.S").read_text()
assert not re.search(r"\b(?:x18|w18|bl|blr|[vdq]8|[vdq]9|[vdq]1[0-5])\b",
                     re.sub(r"/\*.*?\*/", "", assembly, flags=re.S))
save(L / "source-manifest.json", {"schema": 1, "head": HEAD, "id": ID, "parameter": PARAM,
    "archive_sha256": sha(L / "head.tar"), "files": sources, "dependencies": dependencies,
    "tools_and_external_libraries": tools, "libraries": libraries, "builds": builds,
    "runner": load(L / "runner-reuse.json"), "runner_source_binary_binding": preparation,
    "baseline_reference_hash_checks": reference_checks,
    "preservation": "All selected reference C/H bytes match frozen archive; only overlay glue and .S added.",
    "abi": {"calls_per_side": 2000, "leaf_stack_bytes": 0, "x18_unused": True,
            "preserved": ["x19-x29", "d8-d15.low64", "SP"]},
    "sanitizer_scope": "ASan+UBSan instrument oracle.c and selected ntt.c C glue/reference routines; .S uninstrumented. No full KEM C API sanitizer run.",
    "system_library_note": "libSystem is in macOS shared cache; dependency load commands, SDK headers and OS identity retained."})
commands = {}
for p in L.glob("*.command.json"):
    name = p.name.removesuffix(".command.json")
    if name in ("seal", "patch-check", "verify"): continue
    rc = load(L / (name + ".exit.json"))
    assert rc["exit"] in ((0, 2) if name in ("kat-installed", "kat-candidate") else (0,))
    commands[name] = {"command": load(p), "exit": rc, "stdout": name + ".stdout", "stderr": name + ".stderr"}
save(L / "commands.json", {"commands": commands, "make_commands": builds,
    "outputs": "Separate stdout/stderr; ordinary make merges them in each retained build log."})
timing = load(L / "timing-review.json")
decision = timing["decision"]
assert decision == "HOLD"
raw = L / "raw"
raw.mkdir()
for pattern in ("formal-*.json", "formal-*.stdout", "formal-*.stderr", "api-full-records.json"):
    for p in L.glob(pattern): shutil.copy2(p, raw / p.name)
shutil.copytree(L / "kat-installed", raw / "kat-installed")
shutil.copytree(L / "kat-candidate", raw / "kat-candidate")
limits = ["Generated 100-record KAT parity, not official-vector validation.",
    "ASan+UBSan cover arithmetic C/glue and oracle only; assembly and ordinary full KEM API are uninstrumented.",
    "No induced allocation, bit_xof or internal DRNG failure; no unsupported KEM buffer overlap tests.",
    "One formal paired sequence only, 90 samples per side, single thread without hard CPU affinity.",
    "Shared worker allocation; all samples retained, no filtering or exclusive retiming.",
    "Parent alone reviews and publishes; no main repository edits, commit or push by this lane.",
    "Reference builder has no -march; candidate uses unchanged arm_optimization O2 + armv8.4-a+crypto+sha3 flags."]
save(L / "result.json", {"schema": 1, "decision": decision, "id": ID, "parameter": PARAM,
    "baseline_head": HEAD, "state": "sealed", "approaches": [{"number": 1,
        "name": "NEON signed wrapping NTT/INTT butterfly leaf", "decision": decision, "formal_sequences": 1}],
    "libraries": libraries, "correctness": {"status": "PASS", "generated_kat_records_per_side": 100,
        "kat_full_file_exact": True, "official_vectors_checked": False, **api,
        "independent_polynomial_oracle_cases": 8192, "independent_butterfly_oracle_cases": 294912,
        "arithmetic_sanitized_same_cases": True, "ABI_calls_per_side": 2000},
    "performance": timing, "limitations": limits,
    "artifacts": {"patch": "promotion.patch", "source_manifest": "source-manifest.json",
        "proof_manifest": "proof-manifest.json", "binding": "FINAL-BINDING.json", "raw": "raw/",
        "report": "RESULT.md", "commands": "commands.json"}})
wall, cpu = [timing["statistics"][x]["e2e_reduction_percent"] for x in ("wall", "cpu")]
report = f"""# POLARLAC-Light: HOLD

冻结基线：`{HEAD}`。仅 kem-30 / POLARLAC-Light，缓存内隔离工作。
一个小方案：真实 AArch64 NEON `.S` 原地 NTT/INTT butterfly。
pointwise/base_mul、共轭 NTT、采样、FFT 拒绝、SM3、DRNG、KEM/PKE 全部保持参考字节。
每次 inverse 差值先截断 int16；Montgomery 输出及 butterfly 加减保持 int16 wrap。
调用域：256 个系数，Q=257，QINV=-255；helper 两半不重叠，公开转换原地执行。
私钥反序列化可提供任意 int16 输入，oracle 覆盖该域而不依赖小系数假设。

## 正确性

两侧各生成 100 条完整 KAT，568590 字节文件完全相同。退出 2 为 NOKAT，
未比较官方向量。30 条完整 pk/sk/ct/ss 及 165 字节 DRNG 状态精确一致；
60 次交叉解封装，646 个密文/私钥变异案例，25 个 NULL/长度失败案例通过。
失败后 64 字节 DRNG 输出及状态一致；输入不变、输出 canary 与 0..15 字节偏移检查通过。
变异密文保持返回 0 的 implicit rejection 行为。
独立整数商/模运算及数学生成根表 oracle：8192 个完整转换、294912 个 butterfly 案例，
ASan+UBSan 跑过相同案例。汇编未插桩；未运行完整 KEM C API sanitizer。
ABI 每侧 2000 调用检查 x19-x29、d8-d15 低 64 位及 SP；汇编 leaf 无栈、无 x18。

## 正式测量

固定 runner，原 48 字节 sample-index seed，56 字节消息，每侧 3 批 x 30 条样本。
配对顺序 ref/candidate、candidate/ref、ref/candidate；仅一次正式序列。
E2E 是逐样本实际 keygen+encaps+decaps wall/CPU 耗时之和。
Wall 均值/中位数 reduction：{wall['mean']:.6f}% / {wall['median']:.6f}%。
CPU 均值/中位数 reduction：{cpu['mean']:.6f}% / {cpu['median']:.6f}%。
未达到 wall 两项 >=1% 且 CPU 两项 >0，结论 HOLD，无调参、无剔除、无独占复测。
公开 checksum 已与 30 条完整输出记录绑定，秘密输出由直接 API/KAT 比较验证。

## 封存

普通 O2 reference builder、真实 CMake install 与安装库字节一致证据已保留；
candidate 使用未修改的 tools/arm_optimization.py build，jobs=1。
source-manifest.json 含选择源码、依赖闭包/SDK 头快照、工具/外部库身份及实际编译链接参数。
proof-manifest.json、FINAL-BINDING.json 绑定结果、源码 patch 与全部证据；
commands.json 索引实际命令、退出码及完整输出，raw/ 保存全部正式样本、完整 API 与 KAT。
主仓库、参考源码和工具均未由本 lane 改动；父级发布新 HEAD 不改变本轮冻结基线。
仅父级审核/发布，本 lane 未提交、推送。
"""
(L / "RESULT.md").write_text(report)
excluded = {"proof-manifest.json", "FINAL-BINDING.json", "seal-verification.json"}
excluded |= {name + suffix for name in ("seal", "patch-check", "verify")
             for suffix in (".command.json", ".exit.json", ".stdout", ".stderr")}
files = {}
for p in L.rglob("*"):
    if not p.is_file() or p.is_symlink(): continue
    relative = str(p.relative_to(L))
    if relative in excluded: continue
    if (p.parent == L and p.suffix in (".json", ".md", ".py", ".c", ".S", ".patch", ".stdout", ".stderr")
        or relative.startswith(("proof-source/", "timing-source/", "raw/", "runner-provenance/", "overlay/", "attempt-history/"))
        or relative in ("installed/build/build.json", "installed/build/kem-30.build.log",
                        "candidate/build/kem-30.build.json", "candidate/build/kem-30.build.log",
                        "installed/cmake/CMakeCache.txt", "installed/cmake/install_manifest.txt",
                        "installed/selection.json", "reference-install.json")):
        files[relative] = sha(p)
binaries = {**libraries, "archive": {"path": str(L / "head.tar"), "sha256": sha(L / "head.tar")},
            **{name: {"path": str(L / name), "sha256": sha(L / name)}
               for name in ("timing-runner", "ngcc_kat", "oracle", "oracle-sanitized", "abi")}}
save(L / "proof-manifest.json", {"schema": 1, "files": files, "binaries": binaries,
    "excluded_finalization_records": sorted(excluded)})
save(L / "FINAL-BINDING.json", {"schema": 1, "decision": decision, "baseline_head": HEAD,
    "files": {name: sha(L / name) for name in ("result.json", "RESULT.md", "promotion.patch",
        "source-manifest.json", "proof-manifest.json")}})
print(json.dumps({"decision": decision, "source_files": len(sources), "proof_files": len(files),
                  "result": str(L / "result.json")}))
