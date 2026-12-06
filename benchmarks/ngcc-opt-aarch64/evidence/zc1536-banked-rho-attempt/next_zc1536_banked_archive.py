"""Reuse intermediate archive logic for the sealed r88 attempt."""
from next_pair import H


def main():
    source = (H/"next_zc1536_attempt_archive.py").read_text()
    assert source.count('zc1536-sha3-{group}-r87') == 1
    source = source.replace('zc1536-sha3-{group}-r87', 'zc1536-banked-{group}-r88')
    source = source.replace('zc1536-sha3-fused-attempt', 'zc1536-banked-rho-attempt')
    source = source.replace('DM-1536-512 达到同批测量收益门槛并完成父级重建，其余八项为 HOLD。',
        'DM-1536-512/768、EDMC-1536-768/1024 达到同批测量收益门槛并完成父级重建，其余五项为 HOLD。')
    source = source.replace('# ZC 1536 位 SHA3 指令合并尝试', '# ZC 1536 位寄存器轮换尝试')
    source = source.replace('使用 BCAX 实现逐次更新的 χ，EOR3 计算列奇偶，XAR 实现向量旋转。',
        '使用 BCAX、EOR3、XAR，ρ 轮换寄存器组，θ 将两次旋转异或合并为两条 XAR。')
    source = source.replace('"next_zc1536_attempt_archive.py", "next_coverage_report.py"',
        '"next_zc1536_attempt_archive.py", "next_zc1536_banked.py", "next_zc1536_banked_asm.py", "next_zc1536_banked_archive.py", "next_coverage_report.py"')
    helper = H/"next_zc1536_banked_archive_frozen.py"
    assert not helper.exists()
    helper.write_text(source)
    namespace = {"__name__": "banked_archive", "__file__": str(helper)}
    exec(compile(source, str(helper), "exec"), namespace)
    namespace["main"]()


if __name__ == "__main__":
    main()
