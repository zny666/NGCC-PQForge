"""Prepare CHAMP publication preserving its original single-call raw samples."""
from next_pair import H


def main():
    report = (H/"next_qsh_block_report.py").read_text()
    report = report.replace("from next_qsh_published_prior import check\n", "")
    report = report.replace("hash-qsh-padded-blocks", "hash-champ-first-byte")
    report = report.replace("hash-24", "hash-04").replace("QSH", "CHAMP")
    report = report.replace('{"CHAMP-512", "CHAMP-768", "CHAMP-1024"}', '{"CHAMP-512", "CHAMP-1024"}')
    report = report.replace('count = 66 if p == "CHAMP-512" else 63', "count = 64")
    report = report.replace('len(prior["raw_sha256"]) == 9', 'len(prior["raw_sha256"]) == 6')
    start = report.index('    old = check(root/"predecessor"')
    report = report[:start]+'''    arrays = {s:{c:[] for c in ("wall", "cpu")} for s in ("baseline", "optimized")}
    fingerprints = []
    for value in prior["raw_sha256"].values():
        files = [f for f in root.rglob("*.json") if sha(f) == value]
        assert len(files) == 1
        raw = load(files[0])
        reference = raw["actual_backend"] == "Reference_Implementation"
        raw_check(raw, "hash-04", p, reference)
        assert raw["hash_repetitions"] == 1
        side = "baseline" if reference else "optimized"
        for clock, key in (("wall", "measurements"), ("cpu", "cpu_measurements")):
            arrays[side][clock].extend(r["hash"] for r in raw[key])
        fingerprints.append(raw["public_case_fnv1a64"])
    assert all(v == fingerprints[0] for v in fingerprints)
    for side, clocks in arrays.items():
        for clock, values in clocks.items():
            stats = summary(values)
            for key in ("mean_us", "median_us"):
                assert abs(prior["statistics"][side][clock][key]-stats[key]) < 1.1e-6
                if side == "optimized" and clock == "wall":
                    assert all(abs(float(row[key])-stats[key]) < 1.1e-6 for row in previous)
    return dict(status="PASS", parameter=p, raw_records=9, prior_raw_records=6)
'''
    (H/"next_champ_identity_report.py").write_text(report)
    release = (H/"next_qsh_block_release.py").read_text()
    release = release.replace("next_qsh_block_", "next_champ_identity_")
    release = release.replace("from next_qsh_published_prior import collect", "from next_hash_tail_prior_archive import collect")
    release = release.replace("hash-24", "hash-04").replace("QSH", "CHAMP")
    release = release.replace('p.lower()+"-padded-blocks"', 'p.lower()+"-first-byte"')
    start = release.index('    for name in ("next_champ_identity_release.py"')
    end = release.index('        copy(H/name, dest/"tools"/name)', start)
    release = release[:start]+'''    for name in ("next_champ_identity_release.py", "next_champ_identity_report.py",
                 "next_champ_identity_trial.py", "next_champ_identity.py", "next_champ_model.py",
                 "next_champ_identity_audit_fixed.py", "next_champ_identity_audit.py",
                 "next_champ_identity_prepare.py", "next_champ_identity_audit_fix_prepare.py",
                 "next_champ_identity_release_prepare.py", "next_mozi_release.py", "next_chash_release.py",
                 "next_chash_report.py", "next_hash_trial_verify.py", "next_hash_tail_prior_archive.py",
                 "next_coverage_release.py", "next_coverage_resume.py", "next_small_hash_trial.py",
                 "next_pair.py", "next_hash_direct_report_evidence.py", "next_coverage_report.py"):
'''+release[end:]
    release = release.replace("冻结初始状态优化实现→批量构造填充块", "冻结此前汇编实现→首字节单位矩阵乘法消除")
    release = release.replace("批量构造填充块", "首字节单位矩阵乘法消除")
    release = release.replace("批量复制完整消息片段，直接插入位填充和长度字段，再按 32/64 位字读取；现有常量初始状态和汇编保持一致。",
                            "非空整字节消息直接以首字节对应的矩阵初始化，省去单位矩阵与首字节矩阵的一次乘法；空消息与不足八位消息保留原路径。")
    release = release.replace("三组受影响的参数", "两组受影响的参数")
    release = release.replace("独立字级置换与分块树 Hash 模型", "独立大整数矩阵连乘与逐项求逆模型")
    release = release.replace("previous 保留旧表与三组参数各含九份原始测量的完整初始状态优化证据包，包含其前次发布记录。",
                            "previous 保留旧表、资格测量计划与结果，以及各参数六份每样本单次调用的原始测量。")
    release = release.replace("接口检查覆盖位填充、块边界和多块树结构", "接口检查覆盖非整字节消息、长消息和重叠输出")
    release = release.replace("replaced_rows=6", "replaced_rows=4")
    (H/"next_champ_identity_release.py").write_text(release)
    check = (H/"next_qsh_block_final_check.py").read_text()
    check = check.replace("next_qsh_block_", "next_champ_identity_").replace("hash-24", "hash-04")
    check = check.replace('p.lower()+"-padded-blocks"', 'p.lower()+"-first-byte"')
    check = check.replace('("arx32.S", "arx64.S")', '("mul512.S", "mul1024.S")')
    check = check.replace("QSH PADDED BLOCK FINAL SOURCE AND SIX ROWS PASS", "CHAMP FIRST BYTE FINAL SOURCE AND FOUR ROWS PASS")
    (H/"next_champ_identity_final_check.py").write_text(check)
    print("CHAMP FIRST BYTE RELEASE HELPERS PREPARED", flush=True)


if __name__ == "__main__":
    main()
