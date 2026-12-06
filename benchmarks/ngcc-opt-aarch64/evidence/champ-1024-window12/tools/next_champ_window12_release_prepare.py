"""Prepare separate window publication helpers; leave first-byte tools frozen."""
from next_pair import H


def main():
    prior = (H/"next_qsh_published_prior.py").read_text()
    prior = prior.replace("QSH", "CHAMP").replace("hash-24", "hash-04")
    prior = prior.replace("next_qsh_initial_report", "next_champ_identity_report")
    prior = prior.replace('parameter.lower()+"-initial-state"', 'parameter.lower()+"-first-byte"')
    (H/"next_champ_window12_prior.py").write_text(prior)
    report = (H/"next_champ_identity_report.py").read_text()
    report = report.replace("hash-champ-first-byte", "hash-champ-twelve-bit-window")
    report = report.replace("count = 64", "count = 96")
    report = report.replace("prior_raw_records=6", "prior_raw_records=9")
    report = report.replace('len(prior["raw_sha256"]) == 6', 'len(prior["raw_sha256"]) == 9')
    start = report.index('    arrays = {s:')
    end = report.index('    return dict(', start)
    report = report[:start]+'''    from next_champ_window12_prior import check
    old = check(root/"predecessor", p, previous, load(dest/"current/build.json"))
    for key in old:
        assert prior[key] == old[key]
'''+report[end:]
    (H/"next_champ_window12_report.py").write_text(report)
    release = (H/"next_champ_identity_release.py").read_text()
    release = release.replace("next_champ_identity", "next_champ_window12")
    release = release.replace("from next_hash_tail_prior_archive import collect",
                              "from next_champ_window12_prior import collect")
    release = release.replace('p.lower()+"-first-byte"', 'p.lower()+"-window12"')
    release = release.replace('"next_champ_window12_audit.py",', '"next_champ_window12_prior.py",')
    release = release.replace('"next_champ_window12_prepare.py", "next_champ_window12_audit_fix_prepare.py",',
                              '"next_champ_window12_prepare.py",')
    release = release.replace("首字节单位矩阵乘法消除", "12 位窗口矩阵乘法")
    release = release.replace("非空整字节消息直接以首字节对应的矩阵初始化，省去单位矩阵与首字节矩阵的一次乘法；空消息与不足八位消息保留原路径。",
                              "每三个完整字节用两个 12 位窗口处理，首窗口直接初始化矩阵；剩余字节和不足八位消息沿用既有路径。")
    release = release.replace("previous 保留旧表、资格测量计划与结果，以及各参数六份每样本单次调用的原始测量。",
                              "previous 保留完整的首字节优化证据包及其九份原始测量，并核对此前发布源码与冻结当前构建的依赖哈希。")
    release = release.replace("收益对应本机 56 字节负载。",
                              "收益对应本机 56 字节热调用负载，不含一次性建表成本。512/1024 参数新增表分别占 256/512 KiB；首次调用需构造 4096 项窗口表。")
    release = release.replace('print("CHAMP RELEASE PHASE PASS"', 'print("CHAMP WINDOW RELEASE PHASE PASS"')
    (H/"next_champ_window12_release.py").write_text(release)
    final = (H/"next_champ_identity_final_check.py").read_text()
    final = final.replace("next_champ_identity", "next_champ_window12")
    final = final.replace('p.lower()+"-first-byte"', 'p.lower()+"-window12"')
    final = final.replace("FIRST BYTE", "TWELVE BIT WINDOW")
    (H/"next_champ_window12_final_check.py").write_text(final)
    refresh = (H/"next_champ_identity_report_refresh.py").read_text()
    refresh = refresh.replace("next_champ_identity", "next_champ_window12")
    refresh = refresh.replace("champ-identity-report-01", "champ-window12-report-01")
    refresh = refresh.replace("champ_identity", "champ_window12")
    refresh = refresh.replace("== 12", "== 18")
    refresh = refresh.replace("首字节单位矩阵乘法消除", "12 位窗口矩阵乘法")
    refresh = refresh.replace('p.lower()}-first-byte', 'p.lower()}-window12')
    refresh = refresh.replace("FIRST BYTE", "TWELVE BIT WINDOW")
    (H/"next_champ_window12_report_refresh.py").write_text(refresh)
    print("CHAMP WINDOW PUBLICATION HELPERS PREPARED", flush=True)


if __name__ == "__main__":
    main()
