"""Prepare S-box publication against the selected, actually installed predecessor."""
from next_pair import H
import sys


def main(predecessor):
    assert predecessor in ("bytepadding", "blockstream")
    prior = (H/"next_vedak_blockstream_prior.py").read_text()
    prior = prior.replace("next_vedak_bytepadding_report", f"next_vedak_{predecessor}_report")
    prior = prior.replace('parameter.lower()+"-bytepadding"', f'parameter.lower()+"-{predecessor}"')
    (H/"next_vedak_sboxfour_prior.py").write_text(prior)
    report = (H/"next_vedak_blockstream_report.py").read_text()
    report = report.replace("hash-vedak-block-stream", "hash-vedak-four-chain-sbox")
    report = report.replace("next_vedak_blockstream_prior", "next_vedak_sboxfour_prior")
    (H/"next_vedak_sboxfour_report.py").write_text(report)
    release = (H/"next_vedak_blockstream_release.py").read_text()
    release = release.replace("next_vedak_blockstream", "next_vedak_sboxfour")
    release = release.replace('p.lower()+"-blockstream"', 'p.lower()+"-sboxfour"')
    release = release.replace("固定缓冲区逐块吸收", "四路交错 S-box 查表")
    release = release.replace("用 192 字节局部缓冲区逐块构造填充并吸收，消除整条消息的 calloc/free，保持尾部有效位与两个填充标志。",
                              "每轮交错处理四个独立 16 字节向量，循环从 20 次减为 5 次；用 LDP/STP 访问恰好 40 个状态字，仅使用调用者保存寄存器。")
    release = release.replace("previous 保存完整按字节复制优化证据包及各参数九份原始测量，每样本 256 次调用，并将此前采用的全部源码依赖绑定到冻结当前构建。",
                              "previous 保存完整此前发布证据包及各参数九份原始测量，每样本 256 次调用，并将此前采用的全部源码依赖绑定到冻结当前构建。")
    release = release.replace("VEDAK BLOCK STREAM", "VEDAK FOUR CHAIN SBOX")
    (H/"next_vedak_sboxfour_release.py").write_text(release)
    final = (H/"next_vedak_blockstream_final_check.py").read_text()
    final = final.replace("next_vedak_blockstream", "next_vedak_sboxfour").replace("-blockstream", "-sboxfour")
    start = final.index('    for name in ("sbox.S"')
    end = final.index("    rows = ", start)
    final = final[:start]+'''    for p in t.parameters:
        rel = root+"/glue/"+p+"/CryptHash_AlgorithmInstance.c"
        assert sha(R/rel) == sha(t.lane/"current/project"/rel)
'''+final[end:]
    final = final.replace("assembly_unchanged=True", "c_glue_unchanged=True").replace("BLOCK STREAM", "FOUR CHAIN SBOX")
    (H/"next_vedak_sboxfour_final_check.py").write_text(final)
    refresh = (H/"next_vedak_blockstream_report_refresh.py").read_text()
    refresh = refresh.replace("next_vedak_blockstream", "next_vedak_sboxfour")
    refresh = refresh.replace("vedak-blockstream", "vedak-sboxfour").replace("vedak_blockstream", "vedak_sboxfour")
    refresh = refresh.replace("-blockstream", "-sboxfour").replace("固定缓冲区逐块吸收", "四路交错 S-box 查表")
    refresh = refresh.replace("BLOCK STREAM", "FOUR CHAIN SBOX")
    (H/"next_vedak_sboxfour_report_refresh.py").write_text(refresh)
    print("VEDAK SBOX FOUR PUBLICATION HELPERS PREPARED", predecessor, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
