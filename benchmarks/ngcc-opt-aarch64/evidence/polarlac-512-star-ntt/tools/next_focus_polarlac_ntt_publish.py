"""Fresh publisher adapter sealing full NTT and actual predecessor evidence."""
import inspect
import shutil
import next_focus_polarlac_pointwise_publish as publish
import next_focus_polarlac_ntt_main as main_release
import next_focus_polarlac_ntt_screen as screen
from next_pair import R, H, sha, save
import verify_polarlac_ntt_evidence as verifier

publish.release = main_release.release
publish.T = publish.release.T
publish.G = publish.release.G
publish.screen = screen
publish.verifier = verifier

def main():
    source = inspect.getsource(publish.package)
    source = source.replace('p.lower() + "-pointwise"', 'p.lower() + "-ntt"')
    source = source.replace('("api", "oracle", "runner-abi", "symmetric", "decoder")',
                            '("api", "oracle", "runner-abi", "symmetric", "transform")')
    source = source.replace('p.lower() + "-new-coverage"', 'p.lower() + "-pointwise"')
    marker = '    for file in (screen.L / p).iterdir():'
    assert source.count(marker) == 1
    source = source.replace(marker, '''    shutil.copytree(prior, d / "previous/release")
    a["previous_manifest_sha256"] = sha(prior / "manifest.json")
    copy(release.confirmation.L / p / "confirmation.json", d / "confirmation.json")
''' + marker)
    marker = '    save(d / "acceptance.json", a)'
    assert source.count(marker) == 1
    source = source.replace(marker, '''    for file in H.glob("next_focus_polarlac_ntt_*.py"):
        copy(file, d / "tools" / file.name)
    copy(R / "tools/verify_polarlac_ntt_evidence.py", d / "tools/verify_polarlac_ntt_evidence.py")
''' + marker)
    source = source.replace("八块并行点乘", "八系数 NTT 蝶形")
    source = source.replace("NEON 同时计算八个八系数小块，保留 int16_t 转换及 Montgomery 代表元。",
                            "NEON 并行计算八系数正逆变换蝶形，保留 int16_t 溢出转换、Montgomery 代表元及 twiddle 索引。")
    source = source.replace("输出与输入完全别名时直接计算，部分重叠时沿用原始顺序。",
                            "四种正逆变换通过实际库的完整整数、精确页面边界及 ABI 检查，每侧 2,048 组；原点乘别名检查继续保留。")
    source = source.replace("10,240", "12,288")
    scope = dict(vars(publish), shutil=shutil)
    exec(compile(source, __file__, "exec"), scope)
    publish.package = scope["package"]
    publish.main()

if __name__ == "__main__":
    main()
