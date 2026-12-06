"""Generate separate Vedak publication helpers without touching frozen trial tools."""
from next_pair import H


def main():
    report = (H/"next_champ_window12_report.py").read_text()
    report = report.replace("CHAMP", "Vedak").replace("hash-04", "hash-27")
    report = report.replace("hash-champ-twelve-bit-window", "hash-vedak-byte-padding")
    report = report.replace('{"Vedak-512", "Vedak-1024"}', '{"Vedak-512", "Vedak-768", "Vedak-1024"}')
    report = report.replace("count = 96", 'count = 96 if p == "Vedak-1024" else 98')
    report = report.replace("next_champ_window12_prior", "next_vedak_bytepadding_prior")
    report = report.replace('len(prior["raw_sha256"]) == 9', 'len(prior["raw_sha256"]) == 6')
    report = report.replace("prior_raw_records=9", "prior_raw_records=6")
    (H/"next_vedak_bytepadding_report.py").write_text(report)
    release = (H/"next_champ_identity_release.py").read_text()
    release = release.replace("next_champ_identity", "next_vedak_bytepadding")
    release = release.replace("next_champ_model", "next_vedak_bytepadding_model")
    release = release.replace("from next_hash_tail_prior_archive import collect",
                              "from next_vedak_bytepadding_prior import collect")
    release = release.replace("hash-04", "hash-27").replace('p.lower()+"-first-byte"', 'p.lower()+"-bytepadding"')
    start = release.index('    for name in ("next_vedak_bytepadding_release.py"')
    end = release.index('        copy(H/name, dest/"tools"/name)', start)
    release = release[:start]+'''    for name in ("next_vedak_bytepadding_release.py", "next_vedak_bytepadding_report.py",
                 "next_vedak_bytepadding_prior.py", "next_vedak_bytepadding_trial.py",
                 "next_vedak_bytepadding.py", "next_vedak_bytepadding_model.py",
                 "next_vedak_bytepadding_audit.py", "next_vedak_bytepadding_prepare.py",
                 "next_vedak_bytepadding_release_prepare.py", "next_mozi_release.py",
                 "next_chash_release.py", "next_chash_report.py", "next_hash_trial_verify.py",
                 "next_hash_tail_prior_archive.py", "next_coverage_release.py",
                 "next_coverage_resume.py", "next_small_hash_trial.py", "next_pair.py",
                 "next_hash_direct_report_evidence.py", "next_coverage_report.py"):
'''+release[end:]
    release = release.replace("首字节单位矩阵乘法消除", "按字节复制消息填充")
    release = release.replace("非空整字节消息直接以首字节对应的矩阵初始化，省去单位矩阵与首字节矩阵的一次乘法；空消息与不足八位消息保留原路径。",
                              "完整消息字节使用 memcpy 填入零初始化缓冲区，尾部不足八位只复制有效位，随后保持原有填充标志与置换流程。")
    release = release.replace("两组受影响的参数", "三组受影响的参数")
    release = release.replace("独立大整数矩阵连乘与逐项求逆模型", "独立整数 sponge 与四十轮置换模型")
    release = release.replace("previous 保留旧表、资格测量计划与结果，以及各参数六份每样本单次调用的原始测量。",
                              "previous 保存完整的此前发布证据包及各参数六份原始测量，每样本 256 次调用，并将此前采用的 C 与汇编源码哈希绑定到冻结当前构建。")
    release = release.replace("replaced_rows=4", "replaced_rows=6").replace("CHAMP RELEASE", "VEDAK BYTE PADDING RELEASE")
    (H/"next_vedak_bytepadding_release.py").write_text(release)
    final = (H/"next_champ_identity_final_check.py").read_text()
    final = final.replace("next_champ_identity", "next_vedak_bytepadding").replace("hash-04", "hash-27")
    final = final.replace('p.lower()+"-first-byte"', 'p.lower()+"-bytepadding"')
    final = final.replace('("mul512.S", "mul1024.S")', '("sbox.S", "sbox768.S", "sbox1024.S")')
    final = final.replace("CHAMP FIRST BYTE FINAL SOURCE AND FOUR ROWS", "VEDAK BYTE PADDING FINAL SOURCE AND SIX ROWS")
    (H/"next_vedak_bytepadding_final_check.py").write_text(final)
    refresh = (H/"next_champ_window12_report_refresh.py").read_text()
    refresh = refresh.replace("next_champ_window12", "next_vedak_bytepadding")
    refresh = refresh.replace("champ-window12", "vedak-bytepadding").replace("champ_window12", "vedak_bytepadding")
    refresh = refresh.replace('packages"] == 2', 'packages"] == 3')
    refresh = refresh.replace("12 位窗口矩阵乘法", "按字节复制消息填充")
    refresh = refresh.replace("-window12/README.md", "-bytepadding/README.md")
    refresh = refresh.replace("CHAMP TWELVE BIT WINDOW", "VEDAK BYTE PADDING")
    (H/"next_vedak_bytepadding_report_refresh.py").write_text(refresh)
    print("VEDAK BYTE PADDING PUBLICATION HELPERS PREPARED", flush=True)


if __name__ == "__main__":
    main()
