"""Record completed four-profile release and full-report audit before Git publication."""
import json
import shutil
from pathlib import Path
from next_pair import R, H, C, save, sha
import next_focus_compass_stream_gates as g


def main():
    assert json.loads((g.G/"released.json").read_text())["status"] == "PASS"
    out = R.parent/"deliverables/pqforge-acceleration"
    audit = json.loads((out/"audit.json").read_text())
    assert audit["errors"] == audit["unpaired"] == []
    assert audit["paired_parameters"] == 552 and audit["audits"]["compass_sig_stream_release_packages"] == 4
    d = R/"benchmarks/ngcc-opt-aarch64/evidence/compass-sig-stream-cohort"
    d.mkdir()
    files = [(out/n, d/"full-report"/n) for n in ("audit.json", "PROGRESS.md", "algorithms.csv", "parameters.csv")]
    files += [(Path("/tmp/pqforge_progress.py"), d/"tools/pqforge_progress.py"),
              (Path(__file__), d/"tools"/Path(__file__).name)]
    files += [(Path("/tmp")/n, d/"logs"/n) for n in
              ("pqforge-compass-stream-parent.log", "pqforge-compass-stream-main.log",
               "pqforge-compass-stream-publish.log", "pqforge-focus-more-archive.log", "pqforge-compass-stream-report.log")]
    files += [(g.G/n, d/n) for n in ("parent-completed.json", "main-completed.json", "released.json", "release-helper-freeze.json")]
    for source, target in files:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    (d/"README.md").write_text("""# Compass 签名矩阵流发布与全表核验

四组签名参数均完成独立二次构建和实际主仓库构建；
源码输入、编译标志与完整编译依赖闭包一致，API、签名、密钥和
随机数状态对照、整数模型、页面边界、ABI 与完整提交 KAT 全部通过。
每组的原始数据与五侧输入证据保存在独立 matrix-stream 发布包中。

full-report 保存全部 119 个候选、589 组参数的核验摘要与汇总，
552 个优化参数全部匹配成对证据，errors 和 unpaired 均为空。
四组新发布签名包共核验 36 份原始测量，保存 24 份前序原始数据。
平均加速超过两倍的统计使用各参数证据注明的同批对照；
本轮四组签名改为增量对照，其参考数据仍完整保存在发布包中。

未通过门槛或构建失败的尝试保存在 focus-more-attempts 中。
所有原生任务共享四并行上限，性能采样均为单线程。
UVW 和 UVW-KEM 不参与后续优化或采样。
""")
    save(d/"manifest.json", {str(f.relative_to(d)): sha(f) for f in d.rglob("*") if f.is_file() and f.name != "manifest.json"})
    print("COMPASS STREAM COHORT SNAPSHOT PASS", flush=True)


if __name__ == "__main__":
    main()
