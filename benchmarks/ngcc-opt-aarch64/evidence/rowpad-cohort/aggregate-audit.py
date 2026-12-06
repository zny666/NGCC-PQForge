import csv, json, hashlib, statistics, collections, importlib.util, sys
from pathlib import Path
sys.path.insert(0, "/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization")
import next_polarlac_report as polarlac_report
import next_polarlac_family_report as polarlac_family_report
import next_polarlac_large_report as polarlac_large_report
sys.path.insert(0, "/Users/bytedance/dev/PQForge/tools")
import verify_compass_matrix4_evidence as compass_matrix4_report
import verify_compass_digest_evidence as digest_report
import verify_compass_rejection_evidence as rejection_report
import verify_compass_kem_rejection_evidence as kem_rejection_report
import verify_compass_norm_evidence as norm_report
import verify_polarlac_quartic_evidence as quartic_report
import verify_scloud_fused_evidence as scloud_fused_report
import verify_scloud_transpose_evidence as transpose_report
import verify_scloud_rowpad_evidence as rowpad_report
import verify_polarlac_pointwise_evidence as pointwise_report
import verify_polarlac_ntt_evidence as ntt_report
import verify_compass_sig_stream_evidence_release as compass_sig_stream_report
import next_phoenix_sm3_report as phoenix_sm3_report
import next_chash_report as chash_report
import next_mozi_report as mozi_report
import next_qilin_report as qilin_report
import next_taichi_fold_report as taichi_report
import next_qsh_report as qsh_report
import next_qsh_initial_report as qsh_initial_report
import next_qsh_block_report as qsh_block_report
import next_qilin_padding_fixed_report as qilin_padding_report
import next_qsh_inplace_report as qsh_inplace_report
import next_champ_identity_report as champ_identity_report
import next_champ_window12_report as champ_window12_report
import next_vedak_bytepadding_report as vedak_bytepadding_report
import next_vedak_blockstream_report as vedak_blockstream_report
import next_vedak_sboxfour_report as vedak_sboxfour_report
import next_vedak_hold_report as vedak_hold_report
import next_vedak_fixedp_report as vedak_fixedp_report

ROOT = Path("/Users/bytedance/dev/PQForge")
CACHE = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization")
OUT = Path("/Users/bytedance/dev/deliverables/pqforge-acceleration")
EV = ROOT / "benchmarks/ngcc-opt-aarch64/evidence"
sqisquare_spec = importlib.util.spec_from_file_location(
    "sqisquare_report_evidence",
    "/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/next_sqisquare_report_evidence.py")
sqisquare_report = importlib.util.module_from_spec(sqisquare_spec)
sqisquare_spec.loader.exec_module(sqisquare_report)
hash_spec = importlib.util.spec_from_file_location(
    "hash_direct_report_evidence",
    "/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/next_hash_direct_report_evidence.py")
hash_report = importlib.util.module_from_spec(hash_spec)
hash_spec.loader.exec_module(hash_report)
coverage_spec = importlib.util.spec_from_file_location(
    "coverage_report_evidence",
    "/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/next_zc1536_validate.py")
coverage_report = importlib.util.module_from_spec(coverage_spec)
coverage_spec.loader.exec_module(coverage_report)
opt = {(r["candidate_id"], r["parameter"]): r for r in csv.DictReader((ROOT / "benchmarks/ngcc-opt-aarch64/comparison.csv").open()) if r["operation"] == "end_to_end"}
meta = json.loads((ROOT / "metadata/ngcc/candidates.json").read_text())["candidates"]
names = {r["id"]: r for r in meta}
ref = json.loads((ROOT / "benchmarks/data/aarch64/performance.json").read_text())
ops = {"kem": ["keygen", "encaps", "decaps"], "sign": ["keygen", "sign", "verify"], "hash": ["hash"], "kex": ["complete_protocol"]}
def key(r):
    return r["id"], Path(r["module"]).name[3:-3]
def values(d, category, cpu=False):
    return [sum(m[o] for o in ops[category]) for m in d.get("cpu_measurements" if cpu else "measurements", [])]
def stat(v):
    return {"mean_us": statistics.mean(v)/1000, "median_us": statistics.median(v)/1000} if v else {}
def matches(k, s):
    return k in opt and all(abs(s[t] - float(opt[k][t])) < 1.1e-6 for t in ["mean_us", "median_us"])
evidence = {}
audit = collections.Counter()
errors = []
def install(k, b, c, cpu_b, cpu_c, source, scope, verified):
    if matches(k, c):
        evidence[k] = dict(baseline=b, current=c, cpu_baseline=cpu_b, cpu_current=cpu_c, source=str(source), scope=scope, verified=verified)
        return True
    return False

# Match first, then verify original samples and their digests.
paths = list((CACHE/"repo-compat/qualified-all").glob("*/results.json"))
paths += list((CACHE/"repo-compat").glob("qualified-kem-*/results.json"))
stable = CACHE/"qualification-stable/paired/results.json"
if stable.exists():
    paths.append(stable)
for p in paths:
    d = json.loads(p.read_text())
    for r in d.get("results", []):
        k = r.get("id"), r.get("parameter")
        if k not in opt or k in evidence:
            continue
        s = next((s for s in r.get("summary", []) if s["operation"] == "end_to_end"), None)
        if not s:
            continue
        c = {t: s["optimized_wall_"+t.replace("_us", "_ns")]/1000 for t in ["mean_us", "median_us"]}
        if not matches(k, c):
            continue
        arrays = {kind: {"wall": [], "cpu": [], "cases": {}} for kind in ["baseline", "optimized"]}
        ok = True
        for rec in r.get("records", []):
            q = p.parent/rec["raw"]
            if not q.exists() or hashlib.sha256(q.read_bytes()).hexdigest() != rec["sha256"]:
                errors.append("raw digest missing/mismatch: "+str(q)); ok = False; break
            raw = json.loads(q.read_text())
            if raw.get("validation") != "pass":
                ok = False; break
            a = arrays[rec["kind"]]
            a["wall"].extend(values(raw, names[k[0]]["type"]))
            a["cpu"].extend(values(raw, names[k[0]]["type"], True))
            a["cases"][rec["batch"]] = raw.get("public_case_fnv1a64")
            audit["raw_hashes"] += 1
        if not ok:
            continue
        b, c = [stat(arrays[t]["wall"]) for t in ["baseline", "optimized"]]
        cb, cc = [stat(arrays[t]["cpu"]) for t in ["baseline", "optimized"]]
        pairing = (arrays["baseline"]["cases"] == arrays["optimized"]["cases"]
                   and all(arrays["baseline"]["cases"].values()))
        if not matches(k, c):
            errors.append("raw recomputation mismatch: "+str(k)); continue
        install(k, b, c, cb, cc, p, "参考实现→当前优化实现（同批测量）", "原始数据 SHA256 与统计重算通过；公开输入配对一致" if pairing else "原始数据 SHA256 与统计重算通过；该批未记录完整输入指纹")

# Parent publications sometimes store stats in parent-review rather than publication.
for p in EV.glob("*/publication.json"):
    d = json.loads(p.read_text())
    k = d.get("candidate_id"), d.get("parameter")
    if k not in opt:
        continue
    stats = d.get("statistics")
    source = p
    parent = p.parent/"parent-review.json"
    review = json.loads(parent.read_text()) if parent.exists() else {}
    if not stats and review.get("statistics"):
        stats = review["statistics"]; source = parent
    if not stats or "wall" not in stats or "installed" not in stats["wall"]:
        continue
    w, cpu = stats["wall"], stats.get("cpu", {})
    if not matches(k, w["candidate"]["end_to_end"]):
        continue
    if d.get("workflow") in ("kem-scloud-pair-transpose", "kem-polarlac-pointwise"):
        try:
            validator = transpose_report if d["workflow"] == "kem-scloud-pair-transpose" else pointwise_report
            sealed = validator.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("Pointwise/transpose release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") in ("kem-compass-digest", "signature-compass-digest"):
        try:
            sealed = digest_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS digest validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-polarlac-ntt":
        try:
            sealed = ntt_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("PolarLAC NTT validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-compass-rejection":
        try:
            sealed = kem_rejection_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS KEM rejection validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "signature-compass-rejection":
        try:
            sealed = rejection_report.validate(p.parent)
            audit[d["workflow"] + "_release_packages"] += 1
            audit[d["workflow"] + "_preserved_prior_raws"] += sealed["prior_raw_records"]
            audit[d["workflow"] + "_initial_raws"] += sealed["initial_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS rejection validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") in ("signature-compass-norm","kem-polarlac-quartic"):
        try:
            validator=norm_report if d["workflow"]=="signature-compass-norm" else quartic_report
            sealed=validator.validate(p.parent)
            audit[d["workflow"]+"_release_packages"]+=1
            audit[d["workflow"]+"_initial_raws"]+=sealed["initial_raw_records"]
        except (AssertionError,KeyError,ValueError,FileNotFoundError) as error:
            errors.append("Norm/quartic validation failed: "+str(p)+": "+str(error))
            continue
    if d.get("workflow") == "kem-scloud-rowpad":
        try:
            sealed=rowpad_report.validate(p.parent)
            audit["scloud_rowpad_release_packages"]+=1
            audit["scloud_rowpad_preserved_prior_raws"]+=sealed["prior_raw_records"]
        except (AssertionError,KeyError,ValueError,FileNotFoundError) as error:
            errors.append("Rowpad release validation failed: "+str(p)+": "+str(error))
            continue
    if d.get("workflow") == "signature-compass-matrix-stream":
        try:
            sealed = compass_sig_stream_report.validate(p.parent)
            audit["compass_sig_stream_release_packages"] += 1
            audit["compass_sig_stream_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS signature stream validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-scloud-fused-squeeze":
        try:
            sealed = scloud_fused_report.validate(p.parent)
            audit["scloud_fused_release_packages"] += 1
            audit["scloud_fused_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("Scloud fused squeeze validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-compass-matrix4":
        try:
            sealed = compass_matrix4_report.validate(p.parent)
            audit["compass_matrix4_release_packages"] += 1
            audit["compass_matrix4_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("COMPASS matrix4 validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "sqisquare-public-window":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = sqisquare_report.validate(p.parent)
            audit["sqisquare_release_packages"] += 1
            audit["sqisquare_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("SQISquare sealed release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-new-coverage":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = coverage_report.validate(p.parent)
            audit["hash_new_coverage_packages"] += 1
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("New hash coverage release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-fused-lookup":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = chash_report.validate(p.parent)
            audit["chash_refinement_packages"] += 1
            audit["chash_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("C Hash fused lookup validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-mozi-fused-xor":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = mozi_report.validate(p.parent)
            audit["mozi_refinement_packages"] += 1
            audit["mozi_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("MOZI fused XOR validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-qilin-xar":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = qilin_report.validate(p.parent)
            audit["qilin_refinement_packages"] += 1
            audit["qilin_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("QILIN XAR validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-taichi-folded-loads":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = taichi_report.validate(p.parent)
            audit["taichi_refinement_packages"] += 1
            audit["taichi_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("TaiChi XAR validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-qsh-initial-state":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = qsh_initial_report.validate(p.parent)
            audit["qsh_initial_packages"] += 1
            audit["qsh_initial_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("QSH initial state validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") in ("hash-qsh-padded-blocks", "hash-qilin-partial-block", "hash-qsh-inplace-chaining", "hash-champ-first-byte", "hash-champ-twelve-bit-window", "hash-vedak-byte-padding", "hash-vedak-block-stream", "hash-vedak-four-chain-sbox", "hash-vedak-fixed-permutation"):
        if d.get("state") != "RELEASED":
            continue
        label, validator = {
            "hash-qsh-padded-blocks": ("qsh_block", qsh_block_report),
            "hash-qilin-partial-block": ("qilin_padding", qilin_padding_report),
            "hash-qsh-inplace-chaining": ("qsh_inplace", qsh_inplace_report),
            "hash-champ-first-byte": ("champ_identity", champ_identity_report),
            "hash-champ-twelve-bit-window": ("champ_window12", champ_window12_report),
            "hash-vedak-byte-padding": ("vedak_bytepadding", vedak_bytepadding_report),
            "hash-vedak-block-stream": ("vedak_blockstream", vedak_blockstream_report),
            "hash-vedak-four-chain-sbox": ("vedak_sboxfour", vedak_sboxfour_report),
            "hash-vedak-fixed-permutation": ("vedak_fixedp", vedak_fixedp_report),
        }[d["workflow"]]
        try:
            sealed = validator.validate(p.parent)
            audit[label+"_packages"] += 1
            audit[label+"_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append(label+" validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-qsh-xar":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = qsh_report.validate(p.parent)
            audit["qsh_refinement_packages"] += 1
            audit["qsh_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("QSH XAR validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-whole-sm3":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = polarlac_report.validate(p.parent)
            audit["polarlac_release_packages"] += 1
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("PolarLAC release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-family-sm3":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = polarlac_family_report.validate(p.parent)
            audit["polarlac_family_release_packages"] += 1
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("PolarLAC family release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "kem-whole-refinement":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = polarlac_large_report.validate(p.parent)
            audit["polarlac_refinement_release_packages"] += 1
            audit["polarlac_refinement_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("PolarLAC refinement release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "hash-direct-blocks":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = hash_report.validate(p.parent)
            audit["hash_direct_release_packages"] += 1
            audit["hash_direct_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("Hash sealed release validation failed: " + str(p) + ": " + str(error))
            continue
    if d.get("workflow") == "signature-sm3-refinement":
        if d.get("state") != "RELEASED":
            continue
        try:
            sealed = phoenix_sm3_report.validate(p.parent)
            audit["phoenix_sm3_refinement_packages"] += 1
            audit["phoenix_sm3_preserved_prior_raws"] += sealed["prior_raw_records"]
        except (AssertionError, KeyError, ValueError, FileNotFoundError) as error:
            errors.append("Phoenix SM3 release validation failed: " + str(p) + ": " + str(error))
            continue
    # Original parent raw hashes are checked separately where supplied.
    checked = 0
    for file, digest in review.get("raw_sha256", {}).items():
        q = Path(file)
        if d.get("workflow") in ("kem-compass-matrix4", "kem-scloud-fused-squeeze", "signature-compass-matrix-stream", "kem-scloud-pair-transpose", "kem-polarlac-pointwise", "kem-compass-digest", "signature-compass-digest", "kem-polarlac-ntt", "signature-compass-rejection", "kem-compass-rejection", "signature-compass-norm", "kem-polarlac-quartic", "kem-scloud-rowpad"):
            q = p.parent/"raw"/(file+".json")
        if d.get("workflow") in ("hash-new-coverage", "hash-fused-lookup", "hash-mozi-fused-xor", "hash-qilin-xar", "hash-taichi-folded-loads", "hash-qsh-xar", "hash-qsh-initial-state", "hash-qsh-padded-blocks", "hash-qilin-partial-block", "hash-qsh-inplace-chaining", "hash-champ-first-byte", "hash-champ-twelve-bit-window", "hash-vedak-byte-padding", "hash-vedak-block-stream", "hash-vedak-four-chain-sbox", "hash-vedak-fixed-permutation", "kem-whole-sm3", "kem-family-sm3", "kem-whole-refinement", "signature-sm3-refinement"):
            q = p.parent/"raw"/(file+".json")
        if not q.exists():
            q = p.parent/"raw"/q.name
        if q.exists() and hashlib.sha256(q.read_bytes()).hexdigest() == digest:
            checked += 1; audit["parent_raw_hashes"] += 1
        else:
            errors.append("parent raw digest missing/mismatch: "+file)
    install(k, w["installed"]["end_to_end"], w["candidate"]["end_to_end"],
            cpu.get("installed", {}).get("end_to_end", {}), cpu.get("candidate", {}).get("end_to_end", {}),
            source, d.get("comparison_scope", "此前安装实现→当前发布实现（增量）"),
            f"父级发布统计与当前表一致；核验 {checked} 份父级原始数据哈希" if checked else "父级发布统计与当前表一致；本报告未重新逐文件核验该包")

# Selected release has sample-level CSV.
p = EV/"selected-release/raw.csv"
groups = collections.defaultdict(lambda: collections.defaultdict(list))
for r in csv.DictReader(p.open()):
    groups[(r["candidate_id"], r["parameter"])][r["kind"]].append(r)
for k, g in groups.items():
    if set(g) >= {"baseline", "optimized"}:
        w = {t: stat([float(x["end_to_end_ns"]) for x in g[t]]) for t in g}
        c = {t: stat([float(x["cpu_end_to_end_ns"]) for x in g[t]]) for t in g}
        install(k, w["baseline"], w["optimized"], c["baseline"], c["optimized"], p,
                "此前安装实现→当前发布实现（增量）", "逐样本统计重算与当前表一致")

p = EV/"cedrusc-fors-prefix512s/statistics.json"
d = json.loads(p.read_text())
install(("sign-03", "CEDRUSC-512s"), d["installed"]["wall_ns"]["end_to_end"], d["candidate"]["wall_ns"]["end_to_end"],
        d["installed"]["cpu_ns"]["end_to_end"], d["candidate"]["cpu_ns"]["end_to_end"], p,
        "已优化 WOTS 实现→加入 FORS 前缀优化（增量）", "已发布统计与当前表一致")
p = EV/"octarine-128/result.json"
d = json.loads(p.read_text())
s = d["statistics"]
def convert_ns(s):
    return {k: s[k.replace("_us", "_ns")]/1000 for k in ["mean_us", "median_us"]}
install(("sign-16", "Octarine-128"), convert_ns(s["wall"]["api_sum"]["installed"]), convert_ns(s["wall"]["api_sum"]["candidate"]),
        convert_ns(s["cpu"]["api_sum"]["installed"]), convert_ns(s["cpu"]["api_sum"]["candidate"]),
        p, "此前安装实现→当前发布实现（增量）", "已发布逐样本 API 总耗时统计与当前表一致")
p = EV/"sydo-160f/result.json"
d = json.loads(p.read_text())
install(("sign-28", "sydo_160f"), d["wall_statistics"]["installed"]["end_to_end"], d["wall_statistics"]["candidate"]["end_to_end"],
        {}, {}, p, "此前安装实现→当前发布实现（增量）", "已发布统计与当前表一致；CPU 数据未在此汇总文件中")

rows = []
reference_records = {key(r): r for r in ref["records"]}
for s in ref["statuses"]:
    k = key(s); m = names[k[0]]; o = opt.get(k); e = evidence.get(k)
    r = dict(category=m["type"], candidate_id=k[0], algorithm=m["name"], parameter=k[1], reference_status=s["status"],
             optimization_status="已纳入优化表" if o else ("待补优化数据" if s["status"]=="pass" else "排除" if s["status"]=="excluded" else "受限"),
             current_samples=o["samples"] if o else "", current_mean_us=o["mean_us"] if o else "", current_median_us=o["median_us"] if o else "")
    hist = reference_records.get(k)
    hs = stat(values(hist["data"], m["type"])) if hist else {}
    r.update(reference_mean_us=hs.get("mean_us", ""), reference_median_us=hs.get("median_us", ""))
    r.update(paired_baseline_mean_us="", paired_baseline_median_us="", mean_speedup="", median_speedup="",
             mean_reduction_percent="", median_reduction_percent="", cpu_mean_reduction_percent="", cpu_median_reduction_percent="",
             comparison_scope="", evidence_source="", evidence_validation="", gain_status="尚无当前成对证据" if o else r["optimization_status"])
    if e:
        b,c = e["baseline"],e["current"]
        mean, med = b["mean_us"]/c["mean_us"], b["median_us"]/c["median_us"]
        r.update(paired_baseline_mean_us=b["mean_us"],paired_baseline_median_us=b["median_us"],
                 mean_speedup=mean,median_speedup=med,mean_reduction_percent=(1-1/mean)*100,
                 median_reduction_percent=(1-1/med)*100,comparison_scope=e["scope"],evidence_source=e["source"],evidence_validation=e["verified"])
        cb,cc=e["cpu_baseline"],e["cpu_current"]
        if cb and cc:
            r.update(cpu_mean_reduction_percent=(1-cc["mean_us"]/cb["mean_us"])*100,
                     cpu_median_reduction_percent=(1-cc["median_us"]/cb["median_us"])*100)
        r["gain_status"] = "均值与中位数均降低≥1%" if min(r["mean_reduction_percent"], r["median_reduction_percent"])>=1 else "均值与中位数均降低<1%" if min(mean,med)>1 else "均值与中位数均回退" if max(mean,med)<1 else "指标方向不一致"
    rows.append(r)
assert len(rows)==589 and len({(r["candidate_id"],r["parameter"]) for r in rows})==589
assert len(names)==119
byid=collections.defaultdict(list)
for r in rows: byid[r["candidate_id"]].append(r)
candidates=[]
for m in meta:
    a=byid[m["id"]]; measured=[r for r in a if r["current_mean_us"]!=""]; paired=[r for r in a if r["mean_speedup"]!=""]
    direct=[r for r in paired if r["comparison_scope"].startswith("参考实现")]
    inc=[r for r in paired if r not in direct]
    gains=[r for r in paired if r["gain_status"]=="均值与中位数均降低≥1%"]
    candidates.append(dict(category=m["type"],candidate_id=m["id"],algorithm=m["name"],parameters=len(a),
                           optimized_parameters=len(measured),paired_parameters=len(paired),gain_parameters=len(gains),
                           pending_parameters=sum(r["optimization_status"]=="待补优化数据" for r in a),
                           excluded_parameters=sum(r["reference_status"]=="excluded" for r in a),
                           restricted_parameters=sum(r["reference_status"]=="restricted" for r in a),
                           reference_mean_speedup_min=min((r["mean_speedup"] for r in direct),default=""),
                           reference_mean_speedup_max=max((r["mean_speedup"] for r in direct),default=""),
                           incremental_mean_speedup_min=min((r["mean_speedup"] for r in inc),default=""),
                           incremental_mean_speedup_max=max((r["mean_speedup"] for r in inc),default="")))
OUT.mkdir(parents=True,exist_ok=True)
for filename,data in [("parameters.csv",rows),("algorithms.csv",candidates)]:
    with (OUT/filename).open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=list(data[0]));writer.writeheader();writer.writerows(data)
summary=dict(candidates=len(meta),parameters=len(rows),optimized_candidates=sum(c["optimized_parameters"]>0 for c in candidates),
             optimized_parameters=len(opt),paired_parameters=len(evidence),gain_status=dict(collections.Counter(r["gain_status"] for r in rows if r["current_mean_us"]!="")),
             audits=dict(audit),errors=errors,unpaired=[(r["candidate_id"],r["parameter"]) for r in rows if r["current_mean_us"]!="" and r["mean_speedup"]==""],
             categories={cat:dict(candidates=sum(c["category"]==cat for c in candidates),optimized_candidates=sum(c["category"]==cat and c["optimized_parameters"]>0 for c in candidates),
                                  parameters=sum(r["category"]==cat for r in rows),optimized_parameters=sum(r["category"]==cat and r["current_mean_us"]!="" for r in rows),
                                  paired_parameters=sum(r["category"]==cat and r["mean_speedup"]!="" for r in rows),
                                  gain_parameters=sum(r["category"]==cat and r["gain_status"]=="均值与中位数均降低≥1%" for r in rows)) for cat in ops})
summary["speedup_over_2x_mean"] = sum(r["mean_speedup"]!="" and r["mean_speedup"]>2 for r in rows)
summary["speedup_over_2x_both"] = sum(r["mean_speedup"]!="" and min(r["mean_speedup"],r["median_speedup"])>2 for r in rows)
(OUT/"audit.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False,indent=2))

def fmt(x, digits=2):
    return "—" if x=="" else f"{float(x):.{digits}f}"
def link(p, label):
    return f"[{label}](file://{p})"
def ratio_range(a, b):
    return "—" if a=="" else f"{float(a):.2f}–{float(b):.2f}×" if abs(float(a)-float(b))>0.0001 else f"{float(a):.2f}×"
direct = [r for r in rows if r["comparison_scope"].startswith("参考实现")]
incremental = [r for r in rows if r["mean_speedup"]!="" and r not in direct]
good = [r for r in rows if r["gain_status"]=="均值与中位数均降低≥1%"]
cpu_good = [r for r in good if r["cpu_mean_reduction_percent"]!="" and min(r["cpu_mean_reduction_percent"],r["cpu_median_reduction_percent"])>0]
labels={"kem":"KEM","sign":"签名","hash":"哈希","kex":"密钥交换"}
md = [
    "# PQForge 全部算法加速进展",
    "",
    f"本轮 AArch64 优化覆盖 **{summary['optimized_candidates']} / {len(meta)} 个候选（{summary['optimized_candidates']/len(meta)*100:.1f}%）**、**{len(opt)} / {len(rows)} 组参数（{len(opt)/len(rows)*100:.1f}%）**。"
    f"全部 {len(evidence)} 组均找到与当前表的端到端均值、中位数一致的成对证据；其中 **{len(good)} 组**双指标降低至少 1%，覆盖 **{len(set(r['candidate_id'] for r in good))} 个候选**。",
    "",
    "测量平台为 Apple M4 Pro / macOS / AArch64、单线程，CPU 核心未固定。"
    "本报告汇总该平台的算法优化进展；x86、RISC-V 的加速进度需按各自测量证据另行统计。优化任务持续推进，报告随已验收结果更新。",
    "",
    "## 分类覆盖",
    "",
    "| 类别 | 优化候选 / 全部候选 | 优化参数 / 全部参数 | 双指标降低≥1%的参数 | 已测参数覆盖率 |",
    "|---|---:|---:|---:|---:|",
]
for cat,s in summary["categories"].items():
    md.append(f"| {labels[cat]} | {s['optimized_candidates']} / {s['candidates']} | {s['optimized_parameters']} / {s['parameters']} | {s['gain_parameters']} | {s['optimized_parameters']/s['parameters']*100:.1f}% |")
md += [
    "",
    "## 已测结果分布",
    "",
    "| 端到端结果 | 参数组数 |",
    "|---|---:|",
]
for status,n in summary["gain_status"].items():
    md.append(f"| {status} | {n} |")
md += [
    "",
    f"端到端均值加速超过 2 倍的参数为 **{summary['speedup_over_2x_mean']} 组**；均值与中位数均超过 2 倍的为 **{summary['speedup_over_2x_both']} 组**。",
    "",
    f"双墙钟指标降低至少 1% 的 {len(good)} 组中，{len(cpu_good)} 组同时具备 CPU 均值和中位数下降的汇总证据。"
    "纳入性能表表示已有测量；验收还需要结合各参数的正确性、KAT 范围和 CPU 指标。",
    "",
    f"对照来源分为两种：**{len(direct)} 组**为同批参考实现与当前优化实现的对照；"
    f"**{len(incremental)} 组**为此前安装实现与当前发布实现的增量对照。以下总加速范围和增量加速范围分别标注，跨批次收益保持各自的对照关系。",
    "",
    "加速比 = 对照耗时 / 当前耗时；耗时降低比例 = 1 − 当前耗时 / 对照耗时。"
    "KEM 端到端为逐样本 keygen + encaps + decaps；签名为 keygen + sign + verify；"
    "哈希为 hash；密钥交换采用 complete_protocol。中位数对逐样本总耗时计算。",
    "",
    "## 参考实现对照中的主要收益",
    "",
    "| 算法 | 参数组数 | 端到端均值加速范围 | 端到端中位数加速范围 | 最小样本数 / 每方 |",
    "|---|---:|---:|---:|---:|",
]
for cid in ["kem-26","kem-05","kem-07","kem-10","kem-23","hash-35","hash-03","kex-06"]:
    a=[r for r in direct if r["candidate_id"]==cid]
    if a:
        md.append(f"| {names[cid]['name']} | {len(a)} | {ratio_range(min(r['mean_speedup'] for r in a),max(r['mean_speedup'] for r in a))} | {ratio_range(min(r['median_speedup'] for r in a),max(r['median_speedup'] for r in a))} | {min(int(r['current_samples']) for r in a)} |")
md += [
    "",
    "HQC 的端到端均值加速达到 306.49–637.47×，对应每方仅 3 个样本，适合列为已有测量中的高收益结果，后续应增加样本。"
    "其余长耗时参数也存在每方 5 个样本的测量；明细保留实际样本数。",
    "",
    "## 后续已发布的增量优化",
    "",
    "| 算法参数 | 端到端均值耗时降低 | 中位数耗时降低 | 当前均值（µs） | 证据 |",
    "|---|---:|---:|---:|---|",
]
for r in sorted(incremental,key=lambda r:(r["category"],r["candidate_id"],r["parameter"])):
    md.append(f"| {r['parameter']} | {fmt(r['mean_reduction_percent'])}% | {fmt(r['median_reduction_percent'])}% | {fmt(r['current_mean_us'],6)} | {link(r['evidence_source'],'统计')} |")
md += [
    "",
    "CEDRUSC-512s 的 FORS 前缀优化相对已经完成 WOTS 优化的安装实现，端到端均值再降低 5.28%。"
    "BiT-256、Thunder-768、TSUOV_256 的已发布增量收益分别为均值降低 3.66%、10.27%、11.29%。",
    "",
    "## 全部 119 个候选",
    "",
    "加速范围使用端到端均值。一个算法包含多个参数时，范围包含其已测参数中的回退项。"
    "“有收益”按均值与中位数均降低至少 1% 计；“待补”是参考实现测试通过但尚无优化表数据的参数。",
    "",
]
for cat in ops:
    md += [f"### {labels[cat]}", "", "| 编号 | 算法 | 已测 / 全部参数 | 有收益参数 | 参考实现对照加速 | 已发布增量加速 | 待补 / 排除 / 受限 |",
           "|---|---|---:|---:|---:|---:|---:|"]
    for c in candidates:
        if c["category"]!=cat:continue
        md.append(f"| {c['candidate_id']} | {c['algorithm'].replace('|','/')} | {c['optimized_parameters']} / {c['parameters']} | {c['gain_parameters']} | {ratio_range(c['reference_mean_speedup_min'],c['reference_mean_speedup_max'])} | {ratio_range(c['incremental_mean_speedup_min'],c['incremental_mean_speedup_max'])} | {c['pending_parameters']} / {c['excluded_parameters']} / {c['restricted_parameters']} |")
    md.append("")
md += [
    "## 剩余项与验收状态",
    "",
    "**当前监督范围**：按用户要求，UVW 签名与 UVW-KEM 均排除后续测试、优化和性能测量。下面的覆盖统计保留已有数据，待补数量仅表示历史数据缺口。",
    "",
    f"**尚未进入优化性能表的 {sum(c['optimized_parameters']==0 for c in candidates)} 个候选**："+ "、".join(c["algorithm"] for c in candidates if c["optimized_parameters"]==0)+"。"
    f"全量参数中还有 {sum(c['pending_parameters'] for c in candidates)} 组参考测试通过但待补优化数据，{sum(c['excluded_parameters'] for c in candidates)} 组排除、{sum(c['restricted_parameters'] for c in candidates)} 组受限。",
    "",
    "| 候选 | 待补参数 | 排除参数 | 受限参数 |",
    "|---|---:|---:|---:|",
]
for c in candidates:
    if c["pending_parameters"] or c["excluded_parameters"] or c["restricted_parameters"]:
        md.append(f"| {c['candidate_id']} · {c['algorithm']} | {c['pending_parameters']} | {c['excluded_parameters']} | {c['restricted_parameters']} |")
md += [
    "",
    "**组件优化待完整算法验收**：ReSolveD 的 GF384 全乘为 27.89–29.48×、GF384×GF64 为 58.53–59.97×、VOLE 为 3.72–3.87×；"
    "TRINE-256 的矩阵乘为 9.39–9.58×、矩阵向量乘为 4.24–4.25×、转置矩阵向量乘为 8.25–8.28×。"
    "以上为组件结果，端到端表保留此前发布数据。",
    "",
    link(EV.parent/"components/sign-21/README.md","ReSolveD 组件证据")+" · "+link(EV.parent/"components/sign-30/README.md","TRINE 组件证据"),
    "",
    "**近期已验收并发布**：YuanYang-1024、YuanYang-2048、Vedak-1024、Thunder-1024、BiT-512、TSUOV_512，以及 Thunder-XOF-256 / 384 / 512。"
    "各项实际对照范围和收益见参数表；三组 XOF 通过整字节输出批量复制减少逐位处理开销，每侧 30×3 样本，每样本重复256次并保留未归一化耗时。",
    "",
    "**本批已替换回退参数**：LLH-256 / 512、MoFang-256 / 512 / 256-XOF。LLH 恢复 C 轮函数并按完整块吸收消息；"
    "MoFang 恢复 C 压缩路径并保留批量小端消息读取。每侧均为 30×3 样本，每个样本重复256次。"
    "完整 API、独立整数模型、生成 KAT、ABI、普通 O2 独立重建和实际工作区重建均通过；此前对应表行、源码和六份成对原始测量已归档。",
    "",
    "| 参数 | 均值耗时降低（参考实现对照） | 中位数耗时降低 | 当前均值（µs） |",
    "|---|---:|---:|---:|",
]
for param in ("LLH-256","LLH-512","MoFang-256","MoFang-512","MoFang-256-XOF"):
    r=next((r for r in rows if r["parameter"]==param),None)
    if r and r["mean_speedup"]!="":
        md.append(f"| {param} | {fmt(r['mean_reduction_percent'])}% | {fmt(r['median_reduction_percent'])}% | {fmt(r['current_mean_us'],6)} |")
new_folders = ("phoenix-shake-128f-compact-chi","phoenix-shake-192f-compact-chi",
               "phoenix-shake-256f-compact-chi","phoenix-shake-384f-compact-chi",
               "cedrusc-256f-batch-wots")
if all((EV/f/"main-workspace/verified.json").exists() for f in new_folders):
    md += [
        "",
        "**本批已验收并替换原表**：Phoenix-SHAKE 四组通过 rho/pi 交替寄存器与 chi 原位计算减少复制指令；"
        "CEDRUSC-256f 对四条 WOTS 链批量执行 SM3。每组同时测量参考实现、冻结的此前优化实现和新实现，每方 30×3 样本。"
        "完整 API/随机数状态、100组生成 KAT、整数模型、ABI、独立 O2 重建及实际工作区复核均通过；此前表行、源码与原始测量保留在证据包。",
        "",
        "| 参数 | 相对此前优化实现均值耗时降低 | 中位数耗时降低 | 相对参考实现均值耗时降低 | 证据 |",
        "|---|---:|---:|---:|---|",
    ]
    for folder in new_folders:
        path=EV/folder
        assert json.loads((path/"main-workspace/verified.json").read_text())["status"]=="PASS"
        publication=json.loads((path/"publication.json").read_text())
        wall=publication["statistics"]["wall"]
        inc=wall["incremental_reduction_percent"]
        md.append(f"| {publication['parameter']} | {inc['mean']:.2f}% | {inc['median']:.2f}% | {wall['e2e_reduction_percent']['mean']:.2f}% | {link(path/'README.md','完整证据')} |")
latest_folders=("resolved-alpha-160s-field-aes","resolved-alpha-256s-field-aes",
                "ngcc-2-fused-field","ngcc-3-fused-field",
                "cedrusc-160f-batch-wots",*(f"phoenix-shake-{p}-fused-theta" for p in ("128f","192f","256f","384f")),
                "cedrusc-160s-batch-wots","cedrusc-256s-batch-wots","cedrusalpha-160f-batch-wots",
                "cedrusalpha-160s-batch-wots","cedrusalpha-256s-batch-wots","cedrusalpha-256f-batch-wots",
                "cedrusc-384f-batch-wots","cedrusalpha-384f-batch-wots",
                "cedrusc-384s-batch-wots","cedrusalpha-384s-batch-wots",
                "cedrusc-384f-leaf-prefix-wots",
                "cedrusalpha-384f-leaf-prefix-wots",
                "cedrusc-384s-leaf-prefix-wots","cedrusalpha-384s-leaf-prefix-wots",
                "cedrusc-384s-partial-leaf-prefix-wots","cedrusalpha-384s-partial-leaf-prefix-wots",
                "cedrusalpha-512f-seed-prefix-wots","cedrusalpha-512s-seed-prefix-wots",
                "cedrusc-512f-partial-batch-wots",
                "cedrusc-512s-singleton-seed-prefix-wots",
                "cedrusc-160f-cached-words-wots",
                "cedrusc-160s-cached-words-wots",
                "cedrusc-256f-cached-words-wots","cedrusc-256s-cached-words-wots",
                "cedrusalpha-160f-cached-words-wots","cedrusalpha-160s-cached-words-wots",
                "cedrusalpha-256f-cached-words-wots","cedrusalpha-256s-cached-words-wots",
                "cedrusalpha-512f-cached-words-wots","cedrusalpha-512s-cached-words-wots",
                "cedrusalpha-384f-cached-words-wots","cedrusalpha-384s-cached-words-wots",
                "cedrusc-384f-cached-words-wots","cedrusc-384s-cached-words-wots",
                "cedrusc-512f-cached-words-wots","cedrusc-512s-cached-words-wots",
                "cedrusalpha-160s-partial-batch-wots","cedrusalpha-256s-partial-batch-wots",
                *(f"phoenix-shake-{p}-fused-shake" for p in ("128s","192s","256s","384s","512f","512s")),
                "cedrusc-160f-packed-wots","cedrusc-160s-partial-batch-wots","cedrusc-256s-partial-batch-wots",
                *(f"phoenix-shake-{p}-register-renamed" for p in ("128f","192f","256f","384f")))
accepted_latest=[]
for folder in latest_folders:
    path=EV/folder
    gate=path/"main-workspace/verified.json"
    if gate.exists() and json.loads(gate.read_text())["status"]=="PASS":
        publication=json.loads((path/"publication.json").read_text())
        k=publication["candidate_id"],publication["parameter"]
        if matches(k,publication["statistics"]["wall"]["candidate"]["end_to_end"]):
            accepted_latest.append((path,publication))
if accepted_latest:
    md += ["","## 新增已验收优化","",
           "Phoenix 继续优化 Keccak 轮函数的指令与寄存器调度；"
           "CEDRUSC 与 CEDRUSALPHA 对独立 WOTS 链批量执行普通 SM3。"
           "每组均采用参考实现、冻结的此前优化实现和新实现三方同批测量，每方 30×3 样本。"
           "完整 API、随机数状态、100组生成 KAT、独立整数模型、ABI、普通 O2 重建和实际工作区复核均通过，原表对应数据已替换，此前证据保留。","",
           "| 参数 | 相对此前优化实现均值耗时降低 | 中位数耗时降低 | 相对参考实现均值耗时降低 | 证据 |",
           "|---|---:|---:|---:|---|"]
    for path,publication in accepted_latest:
        wall=publication["statistics"]["wall"]
        inc=wall["incremental_reduction_percent"]
        md.append(f"| {publication['parameter']} | {inc['mean']:.2f}% | {inc['median']:.2f}% | {wall['e2e_reduction_percent']['mean']:.2f}% | {link(path/'README.md','完整证据')} |")
hash_releases = []
for publication_path in sorted(EV.glob("*-direct-blocks/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") != "hash-direct-blocks" or publication.get("state") != "RELEASED":
        continue
    if k not in evidence or not matches(k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        continue
    hash_releases.append((publication_path.parent, publication))
if hash_releases:
    md += ["", "## 哈希算法已验收优化", "",
           "采用参考实现、冻结的此前优化实现和新实现三方轮换同批测量，每方 30×3 样本。"
           "均值与中位数相对两组对照均降低至少 1%，CPU 两项统计均改善；"
           "正确性、ABI、实际工作区重建与封存证据核验通过。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 相对参考实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---:|---:|---|"]
    for path, publication in hash_releases:
        wall = publication["statistics"]["wall"]
        inc, ref_gain = wall["incremental_reduction_percent"], wall["e2e_reduction_percent"]
        md.append(f"| {publication['parameter']} | {inc['mean']:.2f}% | {inc['median']:.2f}% | "
                  f"{ref_gain['mean']:.2f}% | {ref_gain['median']:.2f}% | {link(path/'README.md','完整证据')} |")
mozi_releases = []
for publication_path in sorted(EV.glob("*-fused-xor/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-mozi-fused-xor" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        mozi_releases.append((publication_path.parent, publication))
if mozi_releases:
    md += ["", "## MOZI 三输入异或融合", "",
           "六处 GF(16) 矩阵异或链采用 EOR3 指令。共享汇编的十组参数全部通过完整 Hash/XOF API 验收，"
           "每组参考、冻结此前汇编和候选各 90 个样本。独立模型、ABI、保护页、重叠、RNG、"
           "生成 KAT、编译依赖及主工程重建核验通过，最终表已替换，旧测量证据保留。", "",
           "| 参数 | 相对此前汇编均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in mozi_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
qilin_releases = []
for publication_path in sorted(EV.glob("qilin-*-xar/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-qilin-xar" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        qilin_releases.append((publication_path.parent, publication))
if qilin_releases:
    md += ["", "## QILIN 循环移位优化", "",
           "64 处两指令循环移位改为 XAR 与零向量，三组参数全部通过完整 Hash API 验收。"
           "每组参考、冻结此前汇编与候选各 90 个样本，每样本重复 256 次调用。"
           "独立字级与 sponge 模型、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "最终表已替换，旧测量保留；旧版单次调用的 CPU 零值样本按其时钟精度记录。", "",
           "| 参数 | 相对此前汇编均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in qilin_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
qsh_releases = []
for publication_path in sorted(EV.glob("qsh-*-xar/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-qsh-xar" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        qsh_releases.append((publication_path.parent, publication))
if qsh_releases:
    md += ["", "## QSH 循环移位与 XOR 融合", "",
           "64 位路径的 128 处 XOR 与循环移位合并，96 处独立移位采用 XAR。"
           "QSH-768/1024 全部通过完整 Hash API 验收，每组参考、冻结此前汇编与候选各 90 个样本。"
           "独立置换与分块树 Hash 模型、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "最终表已替换，旧测量保留。", "",
           "| 参数 | 相对此前汇编均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in qsh_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
qsh_initial_releases = []
for publication_path in sorted(EV.glob("qsh-*-initial-state/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-qsh-initial-state" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        qsh_initial_releases.append((publication_path.parent, publication))
if qsh_initial_releases:
    md += ["", "## QSH 固定初始状态预计算", "",
           "使用独立整数模型预计算三种有效参数的固定初始状态，以只读常量表省去每次调用的一次完整置换。"
           "QSH-512/768/1024 全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立分块树 Hash 模型、跨 chunk 与多层树边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "最终表已替换；previous 保留旧表、原始测量及 768/1024 的完整前次发布证据包。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in qsh_initial_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
for pattern, workflow, title, description in (
        ("qsh-*-inplace-chaining/publication.json", "hash-qsh-inplace-chaining",
         "QSH 压缩结果直接写回链状态", "压缩函数完整读取输入链状态后直接写回结果，省去每块一次 512 字节复制。"),
        ("qsh-*-padded-blocks/publication.json", "hash-qsh-padded-blocks",
         "QSH 批量构造填充块", "批量复制消息片段并插入位填充和长度字段，再按字读取，减少逐字节构造开销。"),
        ("qilin-*-partial-block/publication.json", "hash-qilin-partial-block",
         "QILIN 部分尾块直接吸收", "仅吸收实际消息字与填充标记，省去完整零填充缓冲区和空字异或。")):
    releases = []
    for publication_path in sorted(EV.glob(pattern)):
        publication = json.loads(publication_path.read_text())
        k = publication.get("candidate_id"), publication.get("parameter")
        if publication.get("workflow") == workflow and k in evidence and matches(
                k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
            releases.append((publication_path.parent, publication))
    if releases:
        md += ["", "## "+title, "", description+
               "三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
               "独立模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
               "最终表已替换；previous 保留各参数完整前次发布证据包。", "",
               "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
               "|---|---:|---:|---|"]
        for path, publication in releases:
            w = publication["statistics"]["wall"]
            b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
            md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                      f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
champ_releases = []
for publication_path in sorted(EV.glob("champ-*-first-byte/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-champ-first-byte" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        champ_releases.append((publication_path.parent, publication))
if champ_releases:
    md += ["", "## CHAMP 首字节单位矩阵乘法消除", "",
           "以首字节对应的矩阵直接初始化状态，省去初始单位矩阵与该矩阵的一次乘法。"
           "CHAMP-512/1024 均通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立大整数矩阵连乘与逐项求逆模型、非整字节和长消息、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "最终表已替换；previous 保留旧表、资格测量计划与结果，以及各参数六份单次调用原始测量。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in champ_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
champ_window_releases = []
for publication_path in sorted(EV.glob("champ-*-window12/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-champ-twelve-bit-window" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        champ_window_releases.append((publication_path.parent, publication))
if champ_window_releases:
    md += ["", "## CHAMP 12 位窗口矩阵乘法", "",
           "每三个完整字节用两个 12 位窗口处理，首窗口直接初始化矩阵，减少完整消息的矩阵乘法次数。"
           "CHAMP-512/1024 均通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立大整数模型、96 种消息长度、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "previous 保存完整首字节优化证据及其九份原始测量，并绑定此前发布源码与当前构建。"
           "新增表分别占 256/512 KiB，首次调用构造 4096 项；性能收益对应不含一次性建表的 56 字节热调用。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in champ_window_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
vedak_releases = []
for publication_path in sorted(EV.glob("vedak-*-bytepadding/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-vedak-byte-padding" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        vedak_releases.append((publication_path.parent, publication))
if vedak_releases:
    md += ["", "## Vedak 按字节复制消息填充", "",
           "完整消息字节使用 memcpy 填入零初始化缓冲区，尾部不足八位只复制有效位，保持原有填充和置换流程。"
           "Vedak-512/768/1024 全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立整数 sponge 与四十轮置换模型、非整字节与块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "previous 保存完整此前发布包及各参数六份原始测量，并将测量对应的 C 与汇编源码绑定到冻结当前构建。"
           "收益对应本机 56 字节完整 API 负载。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in vedak_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
vedak_stream_releases = []
for publication_path in sorted(EV.glob("vedak-*-blockstream/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-vedak-block-stream" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        vedak_stream_releases.append((publication_path.parent, publication))
if vedak_stream_releases:
    md += ["", "## Vedak 固定缓冲区逐块吸收", "",
           "使用 192 字节局部缓冲区逐块构造填充并吸收，消除整条消息的 calloc/free，保留尾部有效位与两个填充标志。"
           "三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立整数模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "previous 保存完整按字节填充证据及其九份原始测量，并绑定此前发布源码与冻结当前构建。"
           "收益对应本机 56 字节完整 API 负载。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in vedak_stream_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
vedak_sbox_releases = []
for publication_path in sorted(EV.glob("vedak-*-sboxfour/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-vedak-four-chain-sbox" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        vedak_sbox_releases.append((publication_path.parent, publication))
if vedak_sbox_releases:
    md += ["", "## Vedak 四路交错 S-box 查表", "",
           "每次处理四个独立 16 字节向量，交错执行 nibble 查表，循环从 20 次降为 5 次，并用 LDP/STP 访问恰好 40 个状态字。"
           "三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立整数模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "previous 保存完整此前发布证据及其九份原始测量，并绑定此前发布源码与冻结当前构建。"
           "收益对应本机 56 字节完整 API 负载。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in vedak_sbox_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
vedak_fixed_releases = []
for publication_path in sorted(EV.glob("vedak-*-fixedp/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-vedak-fixed-permutation" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        vedak_fixed_releases.append((publication_path.parent, publication))
if vedak_fixed_releases:
    md += ["", "## Vedak 固定 P 置换展开", "",
           "按 PI、ALPHA 与 RHO 常量逐行展开 P 层，保持每行四字的原始输入，消除运行时查表、逐行循环与交换/旋转判断。"
           "三组参数全部通过完整 Hash API 验收，每组参考、冻结当前与候选各 90 个样本，每样本重复 256 次调用。"
           "独立整数模型、块边界、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "previous 保存完整此前发布证据及其九份原始测量，并绑定此前发布源码与冻结当前构建。"
           "收益对应本机 56 字节完整 API 负载。", "",
           "| 参数 | 相对此前实现均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in vedak_fixed_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
taichi_releases = []
for publication_path in sorted(EV.glob("taichi-*-folded-loads/publication.json")):
    publication = json.loads(publication_path.read_text())
    k = publication.get("candidate_id"), publication.get("parameter")
    if publication.get("workflow") == "hash-taichi-folded-loads" and k in evidence and matches(
            k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        taichi_releases.append((publication_path.parent, publication))
if taichi_releases:
    md += ["", "## TaiChi 循环移位与地址合并", "",
           "48 处循环移位采用 XAR，24 处向量地址计算并入加载/存储，六行标量加载采用 LDP。"
           "三组参数全部通过完整 Hash API 验收。"
           "每组参考、冻结此前汇编与候选各 90 个样本，每样本重复 256 次调用。"
           "独立置换与三域 Hash 模型、保护页、重叠、ABI、RNG、生成 KAT、编译依赖和主工程重建核验通过。"
           "最终表已替换，旧测量保留；旧版单次调用的 CPU 零值样本按其时钟精度记录。", "",
           "| 参数 | 相对此前汇编均值耗时降低 | 中位数耗时降低 | 证据 |",
           "|---|---:|---:|---|"]
    for path, publication in taichi_releases:
        w = publication["statistics"]["wall"]
        b, c = w["current"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
coverage_releases = []
for publication_path in sorted(EV.glob("*-new-coverage/publication.json")):
    publication = json.loads(publication_path.read_text())
    if publication.get("workflow") != "hash-new-coverage" or publication.get("state") != "RELEASED":
        continue
    k = publication.get("candidate_id"), publication.get("parameter")
    if k in evidence and matches(k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        coverage_releases.append((publication_path.parent, publication))
if coverage_releases:
    md += ["", "## ZC 新增汇编覆盖", "",
           "完整 Hash API 采用参考、冻结当前对照、候选三方轮换测量，各 90 个样本。"
           "新增覆盖的当前对照是精确参考模块；完整输出、独立整数模型、接口边界、DRNG、ABI、"
           "生成 KAT、父级重建、编译依赖及实际主仓库验证通过。", "",
           "| 参数 | 均值耗时降低 | 中位数耗时降低 | 证据 |", "|---|---:|---:|---|"]
    for path, publication in coverage_releases:
        w = publication["statistics"]["wall"]
        b, c = w["reference"]["end_to_end"], w["candidate"]["end_to_end"]
        md.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                  f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path/'README.md','完整证据')} |")
for folder, description in (
    ("zc1536-basic-neon-attempt", "基础 NEON 九项均为 HOLD"),
    ("zc1536-sha3-fused-attempt", "SHA3 指令合并八项 HOLD、一项达到测量门槛"),
    ("zc1536-banked-rho-attempt", "寄存器轮换五项 HOLD、四项达到测量门槛")):
    path = EV/folder/"README.md"
    if path.exists():
        md += ["", f"**ZC 1536 中间尝试**：{description}；源码与原始测量已封存。{link(path,'尝试记录')}。", ""]
polarlac_publication = EV/"polarlac-light-new-coverage/publication.json"
if polarlac_publication.exists():
    publication = json.loads(polarlac_publication.read_text())
    k = publication["candidate_id"], publication["parameter"]
    if k in evidence and publication["workflow"] == "kem-whole-sm3":
        wall = publication["statistics"]["wall"]
        b, c = wall["reference"]["end_to_end"], wall["candidate"]["end_to_end"]
        md += ["", "## PolarLAC 整段 NTT 与 SM3", "",
               f"POLARLAC-Light 完整 KEM 的平均耗时降低 {(1-c['mean_us']/b['mean_us'])*100:.2f}%，"
               f"中位数降低 {(1-c['median_us']/b['median_us'])*100:.2f}%。"
               "三方轮换各 90 个样本；完整 API、随机数状态、变换整数模型、SM3/XOF 差分、ABI、"
               "100 条生成 KAT、父级与实际仓库重建、编译依赖和封存证据验证通过。"
               "NTT-only HOLD 的源码和原始测量完整保留。"
               +link(polarlac_publication.parent/"README.md", "完整证据")+"。", ""]
family_publications = sorted(EV.glob("polarlac-*-new-coverage/publication.json"))
family_rows = []
for path in family_publications:
    publication = json.loads(path.read_text())
    if publication.get("workflow") != "kem-family-sm3":
        continue
    k = publication["candidate_id"], publication["parameter"]
    if k not in evidence or not matches(k, publication["statistics"]["wall"]["candidate"]["end_to_end"]):
        continue
    w = publication["statistics"]["wall"]
    b, c = w["reference"]["end_to_end"], w["candidate"]["end_to_end"]
    family_rows.append(f"| {publication['parameter']} | {(1-c['mean_us']/b['mean_us'])*100:.2f}% | "
                       f"{(1-c['median_us']/b['median_us'])*100:.2f}% | {link(path.parent/'README.md','完整证据')} |")
if family_rows:
    md += ["", "## PolarLAC 其余参数", "",
           "各参数采用独立头文件，复用 SM3 汇编、XOF 前缀与批量 DRNG；128 另复用整段 NTT。",
           "每组通过完整 KEM 输出和随机数状态逐字节对照、密文逐字节篡改、NULL/长度错误、"
           "SM3/XOF/DRNG 差分、ABI、100 条生成 KAT、父级及实际仓库重建和独立证据复算。",
           "", "| 参数 | 完整 KEM 均值降低 | 中位数降低 | 证据 |", "| --- | ---: | ---: | --- |",
           *family_rows, ""]
refinement_rows = []
for path in sorted(EV.glob("polarlac-*-whole-refinement/publication.json")):
    publication = json.loads(path.read_text())
    k = publication["candidate_id"], publication["parameter"]
    if publication.get("workflow") != "kem-whole-refinement" or k not in evidence:
        continue
    wall = publication["statistics"]["wall"]
    if not matches(k, wall["candidate"]["end_to_end"]):
        continue
    gains = {side: {metric:100*(1-wall["candidate"]["end_to_end"][metric]/wall[side]["end_to_end"][metric])
             for metric in ("mean_us", "median_us")} for side in ("reference", "current")}
    refinement_rows.append(f"| {publication['parameter']} | {gains['current']['mean_us']:.2f}% | "
                           f"{gains['current']['median_us']:.2f}% | {gains['reference']['mean_us']:.2f}% | "
                           f"{gains['reference']['median_us']:.2f}% | {link(path.parent/'README.md','完整证据')} |")
if refinement_rows:
    md += ["", "## PolarLAC 大参数整段变换优化", "",
           "保留此前 SM3/XOF/DRNG 优化，加入参数独立的整段 NTT/INTT。三方轮换各 90 个完整 KEM 样本；"
           "相对参考和冻结当前，墙钟均值与中位数均降低至少 1%，CPU 均改善。"
           "完整 API、整数模型、ABI、生成 KAT、父级及实际仓库重建与独立证据复算通过，原表数据直接替换，原证据保留。",
           "", "| 参数 | 相对此前均值降低 | 中位数降低 | 相对参考均值降低 | 中位数降低 | 证据 |",
           "| --- | ---: | ---: | ---: | ---: | --- |", *refinement_rows, ""]
polarlac_hold=EV/"polarlac-large-whole-hold/README.md"
if polarlac_hold.exists():
    md += ["", "**PolarLAC 大参数整段变换 HOLD**：512 与 512-Star 未达到相对冻结 SM3 优化版本的均值和中位数同时降低至少 1% 的门槛；"
           "正式实现保留原数据，候选源码、完整 API 检查和三方原始样本已封存。"+link(polarlac_hold,"试验记录")+"。", ""]
niike_hold=EV/"niike128-field-schedule-hold/README.md"
if niike_hold.exists():
    md += ["", "**NIIKE-128 算术调度 HOLD**：整数模型、参考代表元、原地运算、页面边界与 ABI 检查通过；"
           "短算术测量墙钟均值耗时增加 42.82%，中位数增加 47.00%，未进入完整协议验证和正式表。"
           +link(niike_hold,"试验记录")+"。", ""]
qctm_hold=EV/"qctm128-row-kernel-hold/README.md"
if qctm_hold.exists():
    md += ["", "**QCTM128 批量乘加 HOLD**：独立整数模型、原地运算、非对齐访问、页面边界和 ABI 检查通过；"
           "短算术测量均值降低 0.23%、中位数降低 2.00%，均值未达门槛，未进入完整 KEM 测试和正式表。"
           +link(qctm_hold,"试验记录")+"。", ""]
renaming_group=Path("/Users/bytedance/Library/Caches/pqforge-supervision/resume-optimization/phoenix-rename-draft/shared-trial-decision.json")
phoenix_sm3_path=EV/"phoenix-sm3-128f-compression/publication.json"
if phoenix_sm3_path.exists():
    pub=json.loads(phoenix_sm3_path.read_text())
    k=pub["candidate_id"],pub["parameter"]
    if k in evidence and matches(k,pub["statistics"]["wall"]["candidate"]["end_to_end"]):
        w=pub["statistics"]["wall"]
        gains={side:{m:100*(1-w["candidate"]["end_to_end"][m]/w[side]["end_to_end"][m])
               for m in ("mean_us","median_us")} for side in ("reference","current")}
        md += ["", "## Phoenix-SM3-128f 内部压缩汇编", "",
               f"完整签名 API 相对此前优化实现均值耗时降低 {gains['current']['mean_us']:.2f}%，"
               f"中位数降低 {gains['current']['median_us']:.2f}%；"
               f"相对参考分别降低 {gains['reference']['mean_us']:.2f}%、{gains['reference']['median_us']:.2f}%。"
               "三方各90个样本、完整密钥和签名/随机数状态对照、独立整数/增量/MGF1模型、页面/重叠/ABI、"
               "100条生成KAT、父级与实际仓库重建、编译依赖和独立证据复算均通过。"
               "原表四行直接替换，原始两份测量与源码已封存。"
               +link(phoenix_sm3_path.parent/"README.md","完整证据")+"。", ""]
if renaming_group.exists():
    decision=json.loads(renaming_group.read_text())
    assert decision["status"]=="HOLD"
    md += ["","**Phoenix 展开与寄存器重排试验 HOLD**：四组完成独立模型、ABI、100组生成 KAT、完整 API 与同批三方测量，"
           "部分参数未满足端到端均值、中位数同时降低至少 1% 的门槛。共享汇编保留已验收的 theta 版本；试验数据与工作流保存在缓存。",""]
refinement_hold = CACHE/"round2-resume/cedrus160f-breadth-r32"
if (refinement_hold/"archive-workflow.exit.json").exists():
    held=json.loads((refinement_hold/"timing-review.json").read_text())
    archived=json.loads((refinement_hold/"archive-workflow.exit.json").read_text())
    if held["decision"]=="HOLD" and archived["exit"]==0:
        inc=held["statistics"]["wall"]["incremental_reduction_percent"]
        md += ["",f"**CEDRUSC-160f 打包试验 HOLD**：相对此前优化实现端到端均值耗时降低 {inc['mean']:.2f}%，"
               f"中位数降低 {inc['median']:.2f}%，未达到双墙钟指标均降低至少 1% 的门槛。"
               "正确性与同批三方测量完成，主表保留已验收实现，试验证据保存在缓存。",""]
for trial, label in (("cedrus160s-breadth-r38","CEDRUSC-160s"),
                     ("cedrus256s-breadth-r39","CEDRUSC-256s"),
                     ("alpha160s-breadth-r50","CEDRUSALPHA-160s"),
                     ("alpha256s-breadth-r51","CEDRUSALPHA-256s")):
    path=CACHE/"round2-resume"/trial
    if not (path/"archive-workflow.exit.json").exists():
        continue
    held=json.loads((path/"timing-review.json").read_text())
    archived=json.loads((path/"archive-workflow.exit.json").read_text())
    if held["decision"]=="HOLD" and archived["exit"]==0:
        inc=held["statistics"]["wall"]["incremental_reduction_percent"]
        mean_change=f"降低 {inc['mean']:.2f}%" if inc["mean"]>=0 else f"增加 {-inc['mean']:.2f}%"
        median_change=f"降低 {inc['median']:.2f}%" if inc["median"]>=0 else f"增加 {-inc['median']:.2f}%"
        md += ["",f"**{label} 部分链批处理试验 HOLD**：相对此前优化实现端到端均值耗时{mean_change}，"
               f"中位数{median_change}，未满足验收门槛；主表保留已验收实现，完整试验证据保存在缓存。",""]
md += [
    "",
    "**此前试验 HOLD**：MoFang-256 混合通用寄存器 / SIMD 方案、LLH-256 四通道 table gather 方案均通过正确性验证，但性能未达门槛，证据保留在缓存，主表采用上述已验收路径。",
    "",
    "**HOLD**：QCTM-128 均值 / 中位数仅降低约 0.88% / 0.67%；NIIKE-128 约回退 39.05% / 39.45%。"
    "POLARLAC-Light 的早期蝶形及 NTT-only 尝试、WChain-V1-512 的早期单轮尝试均为 HOLD，"
    "后续完整实现以当前发布证据为准。早期 ZC-DMC-1280-512 尝试为 HOLD，该参数后续实现已验收。",
    "",
    "**HOLD 新试验**：TRINE-128 的两组参数未达到双墙钟指标至少降低1%的门槛；Thunder-XOF-256 仅替换旋转函数的试验也未达到门槛，已保留证据。"
    "Chinith-128f tight 的中断批次仍缺少最终验收结论。",
    "",
    "## 当前表中的回退参数",
    "",
    "以下为该批已保存测量的均值、中位数均回退；小幅变化和低样本条目需要结合批次波动复核。"
    "具体参数及变化幅度见下表。",
    "",
    "| 参数 | 均值耗时增加 | 中位数耗时增加 | 每方样本数 |",
    "|---|---:|---:|---:|",
]
for r in rows:
    if r["gain_status"]=="均值与中位数均回退":
        md.append(f"| {r['parameter']} | {-r['mean_reduction_percent']:.2f}% | {-r['median_reduction_percent']:.2f}% | {r['current_samples']} |")
for directory, title in (("vedak-blockstream-api-attempt", "Vedak 固定缓冲区逐块吸收"),
                         ("vedak-sboxfour-api-attempt", "Vedak 四路交错 S-box"),
                         ("vedak-fixedp-api-attempt", "Vedak 固定 P 置换")):
    held_root = EV/directory
    if held_root.exists():
        sealed = vedak_hold_report.validate(held_root)
        failed = [r for r in sealed["parameters"] if r["decision"] == "HOLD"]
        details = "；".join(f"{r['parameter']} 相对此前实现墙钟均值降低 {r['reductions_percent']['wall']['mean']:.2f}%、"
                           f"中位数降低 {r['reductions_percent']['wall']['median']:.2f}%" for r in failed)
        md += ["", f"**{title}试验 HOLD**：三组正确性与完整 API 测量通过复核，{details}，未满足全部参数共同门槛。"
               "主工程保持此前已采用实现，27 份原始测量和独立审计已封存。"+link(held_root/"decision.json", "试验证据"), ""]
md += [
    "",
    "## 数据与核验",
    "",
    f"本次核验 {audit['raw_hashes']} 份成对原始测量数据 SHA256 并重算端到端统计，另核验 {audit['parent_raw_hashes']} 份父级证据原始数据哈希；"
    f"{len(evidence)} 组当前参数均匹配证据中的均值、中位数，允许误差为 CSV 六位小数舍入。核验发现差异数为 {len(errors)}。"
    "后续发布包的核验范围、输入指纹记录情况及对照关系在参数 CSV 中逐项列明。",
    "",
    "算法表覆盖 119 个唯一候选，参数表覆盖 589 个唯一候选 / 参数组合。"
    "参数表同时保留参考测量耗时与成对对照耗时；加速比采用成对对照耗时。",
    "",
    link(ROOT/"metadata/ngcc/candidates.json","全部候选清单")+" · "+link(ROOT/"benchmarks/data/aarch64/performance.json","参考原始数据")+" · "+link(ROOT/"benchmarks/ngcc-opt-aarch64/comparison.csv","当前优化性能表"),
    "",
    "[算法汇总 CSV](algorithms.csv) · [全部参数 CSV](parameters.csv) · [核验摘要](audit.json)",
    "",
]

for pattern, title, explanation in (
    ("*-rowpad/publication.json", "Scloud+ 行尾初始化",
     "AES-128/192 仅初始化解码窗口需要的行尾；三轮测量、完整提交 KAT 与主树构建通过。"),
    ("*-pair-transpose/publication.json", "Scloud+ 成对矩阵转置",
     "十组 AES/SHAKE 参数采用 NEON 转置准备 SME 输入；首轮及独立重新编译复测均通过。完整提交 KAT 与主树构建验证通过。"),
    ("*-pointwise/publication.json", "PolarLAC 八块并行点乘",
     "512 与 512-Star 采用 NEON 八块并行点乘；保留整数转换、完全别名和部分重叠语义。五侧完整生成 KAT 一致，参考实现原有作者向量不匹配仍存在。")):
    packages = []
    for path in sorted(EV.glob(pattern)):
        pub = json.loads(path.read_text())
        k = pub["candidate_id"], pub["parameter"]
        if matches(k, pub["statistics"]["wall"]["candidate"]["end_to_end"]):
            packages.append((path, pub))
    if packages:
        md += ["", "## " + title, "", explanation, "",
               "| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |",
               "|---|---:|---:|---|"]
        for path, pub in packages:
            w = pub["statistics"]["wall"]
            gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
                     for m in ("mean_us", "median_us")}
            md.append(f"| {pub['parameter']} | {gains['mean_us']:.2f}% | {gains['median_us']:.2f}% | {link(path.parent/'README.md','完整证据')} |")

digest_packages = []
for path in sorted(EV.glob("*-digest/publication.json")):
    pub = json.loads(path.read_text())
    if pub["workflow"] in ("kem-compass-digest", "signature-compass-digest"):
        k = pub["candidate_id"], pub["parameter"]
        if matches(k, pub["statistics"]["wall"]["candidate"]["end_to_end"]):
            digest_packages.append((path, pub))
if digest_packages:
    md += ["", "## COMPASS 四路摘要转置", "",
           "签名与 KEM 共八组参数通过独立二次构建、完整 KAT 与实际仓库构建验证。主表直接采用独立复测数据；首轮和实际前序完整证据均保留。", "",
           "| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |",
           "|---|---:|---:|---|"]
    for path, pub in digest_packages:
        w = pub["statistics"]["wall"]
        gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
                 for m in ("mean_us", "median_us")}
        md.append(f"| {pub['parameter']} | {gains['mean_us']:.2f}% | {gains['median_us']:.2f}% | {link(path.parent/'README.md','完整证据')} |")

ntt_packages = []
for path in sorted(EV.glob("*-ntt/publication.json")):
    pub = json.loads(path.read_text())
    if pub["workflow"] == "kem-polarlac-ntt":
        k = pub["candidate_id"], pub["parameter"]
        if matches(k, pub["statistics"]["wall"]["candidate"]["end_to_end"]):
            ntt_packages.append((path, pub))
if ntt_packages:
    md += ["", "## PolarLAC 八系数 NTT 蝶形", "",
           "两组参数通过两轮完整 KEM 测量、12,288 组完整整数和页面边界模型、实际库 ABI、二次构建及主树验证。主表直接采用独立复测数据。五侧完整生成 KAT 一致；参考实现原有作者向量不匹配仍存在。", "",
           "| 参数 | 平均耗时下降 | 中位数下降 | 完整证据 |",
           "|---|---:|---:|---|"]
    for path, pub in ntt_packages:
        w = pub["statistics"]["wall"]
        gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
                 for m in ("mean_us", "median_us")}
        md.append(f"| {pub['parameter']} | {gains['mean_us']:.2f}% | {gains['median_us']:.2f}% | {link(path.parent/'README.md','完整证据')} |")

rejection_path = EV/"compass-sig-384-rejection/publication.json"
if rejection_path.exists():
    pub = json.loads(rejection_path.read_text())
    w = pub["statistics"]["wall"]
    gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
             for m in ("mean_us","median_us")}
    md += ["", "## COMPASS-SIG-384 八系数拒绝采样", "",
           f"独立复测完整流程平均耗时下降 {gains['mean_us']:.2f}%，中位数下降 {gains['median_us']:.2f}%。",
           "仅 384 参数启用。两轮完整流程、完整 API 与整数模型、作者 KAT、页面边界、ABI、干净二次构建和主树验证通过。",
           link(rejection_path.parent/"README.md","完整证据"), "",
           link(EV/"small-products-attempts/README.md","小矩阵与采样尝试原始数据")]

kem_rejection_path = EV/"compass-kem-512-rejection/publication.json"
if kem_rejection_path.exists():
    pub = json.loads(kem_rejection_path.read_text())
    w = pub["statistics"]["wall"]
    gains = {m:100*(1-w["candidate"]["end_to_end"][m]/w["current"]["end_to_end"][m])
             for m in ("mean_us","median_us")}
    md += ["", "## COMPASS-KEM-512 八系数拒绝采样", "",
           f"独立复测完整流程平均耗时下降 {gains['mean_us']:.2f}%，中位数下降 {gains['median_us']:.2f}%。",
           "仅 512 参数启用。两轮完整流程、完整 API、整数矩阵与采样模型、作者 KAT、页面边界、干净二次构建和主树验证通过。",
           link(kem_rejection_path.parent/"README.md","完整证据"), "",
           "384 在选择性测试中位数回退，保留原实现。",
           link(EV/"compass-kem-rejection-attempts/README.md","全部尝试与失败原始记录")]
(OUT/"PROGRESS.md").write_text("\n".join(md),encoding="utf-8")
