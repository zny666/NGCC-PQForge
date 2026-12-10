#!/usr/bin/env python3
"""Append the DRNG-SM3 round to the evidence of an already-adopted candidate.

These candidates (kem-06, kem-07, kem-23) already carry a round-one kernel
optimization and a round-two auxfunc SM3 wiring.  This adds round three: the
second, contract-identical sm3_bit_compress inside drng.c.  It refreshes the
top results table from the new qualify run and appends an increment table whose
"previous" column is read from the round-two table, so the published numbers
cannot drift from the measurement.

Usage: python3 tools/add_sm3_drng_round.py kem-23=/path/to/qualify/run ...
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
E = ROOT / "benchmarks/ngcc-opt-rva23/evidence"

ZH_SECTION = """
## 第三轮：DRNG 中的第二份 SM3（增量收益）

第二轮只替换了 `auxfunc.c`。本候选在 `drng.c` 里还有**一份契约完全相同的 `sm3_bit_compress`**，而其 DRNG 被真实 API（不只是 KAT 生成器）调用，因此第二轮的测量低估了 SM3 的占比。本轮把 `drng.c` 的压缩体一并换成同一个共享硬件内核，兼容性核对项与第二轮完全一致（同 IV、同变体常量、同大端装载、同链式、同签名），其余逐字保留。

**增量**（本轮累计 ÷ 第二轮已发布）：

| 参数 | 第二轮 | 本轮累计 | 增量 | KAT |
|---|---:|---:|---:|---|
{rows}
确认运行 `--qualify --batches 3 --workers 1 --cpu 2`，AB/BA 交替，每侧 {n} 个样本，完整 KAT 通过。累计值已同步到本文档顶部结果表与 CSV；**增量才是本轮的新增收益**。
"""

EN_SECTION = """
## Third round: the second SM3 copy inside the DRNG (incremental gain)

Round two only replaced `auxfunc.c`. This candidate ships a **second, contract-identical `sm3_bit_compress` inside `drng.c`**, and its DRNG is called from the real API (not only the KAT generator), so round two understated SM3's share. This round wires that copy to the same shared hardware kernel; the compatibility checks are exactly those of round two (same IV, same variant constants, same big-endian loading, same chaining, same signature), everything else verbatim.

**Increment** (this round's cumulative / round two's published):

| Parameter | Round 2 | Cumulative now | Increment | KAT |
|---|---:|---:|---:|---|
{rows}
Confirmation run `--qualify --batches 3 --workers 1 --cpu 2`, alternating AB/BA, {n} samples per side, full KAT pass. The cumulative column is synced into this document's results table and the CSV; **the increment is this round's new gain**.
"""


def new_rows(run_dir, cid):
    out = {}
    for f in sorted(pathlib.Path(run_dir).glob(f"{cid}/*/result.json")):
        d = json.loads(f.read_text())
        e = [r for r in d["summary"] if r["operation"] == "end_to_end"][0]
        assert d["kat"]["status"] == "pass", (cid, d["parameter"])
        out[d["parameter"]] = (e["baseline_wall_mean_ns"] / e["optimized_wall_mean_ns"],
                               d["status"], e["samples"])
    assert out, cid
    return out


def prev_round(text, zh):
    """Read the previous cumulative column out of the round-two table."""
    head = "| 参数 | 第一轮 | 本轮累计 | 增量 | KAT |" if zh else \
           "| Parameter | Round 1 | Cumulative now | Increment | KAT |"
    i = text.index(head)
    body = text[i + len(head):]
    body = body[:body.index("\n\n")]
    prev = {}
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 5 and c[0] != "---" and not c[1].startswith("---"):
            prev[c[0]] = float(c[2].rstrip("×x"))
    assert prev, "round-two table not found"
    return prev


def refresh_top(text, new, zh):
    head = "| 参数 | KAT | e2e | 状态 |" if zh else "| Parameter set | KAT | e2e | Status |"
    i = text.index(head)
    j = text.index("\n\n", i)
    lines = [head, "|---|---|---:|---|"]
    for p, (v, st, _) in sorted(new.items()):
        lines.append("| %s | pass | %.2f%s | %s |" % (p, v, "×" if zh else "x", st))
    return text[:i] + "\n".join(lines) + text[j:]


def refresh_decision(text, new, zh):
    """The decision line quotes round-one numbers; keep it in sync."""
    i = text.index("- **决定**" if zh else "- **Decision**")
    j = text.index("\n", i)
    line = text[i:j]
    unit = "×" if "×" in line else "x"
    if "–" in line or "-" in line.split(":", 1)[-1].split(";")[0]:
        lo, hi = min(v[0] for v in new.values()), max(v[0] for v in new.values())
        line = re.sub(r"\d+\.\d+[–-]\d+\.\d+" + unit,
                      "%.2f–%.2f%s" % (lo, hi, unit), line)
    for k, (v, _, _) in new.items():
        line = re.sub(re.escape(k) + r" = \d+\.\d+" + unit,
                      "%s = %.2f%s" % (k, v, unit), line)
    return text[:i] + line + text[j:]


def emit(cid, run_dir):
    new = new_rows(run_dir, cid)
    n = sorted({v[2] for v in new.values()})
    assert len(n) == 1, n
    prev_zh = prev_round((E / cid / "README.md").read_text(), True)
    for zh, fn in ((True, "README.md"), (False, "README-en.md")):
        p = E / cid / fn
        t = p.read_text()
        assert "第三轮" not in t and "Third round" not in t, cid
        prev = prev_round(t, zh)
        assert set(prev) == set(new), (cid, set(prev) ^ set(new))
        rows = "".join("| %s | %.2f%s | %.2f%s | %.3f%s | pass |\n"
                       % (k, prev[k], "×" if zh else "x", new[k][0], "×" if zh else "x",
                          new[k][0] / prev[k], "×" if zh else "x")
                       for k in sorted(new))
        t = refresh_top(t, new, zh)
        t = refresh_decision(t, new, zh)
        sec = (ZH_SECTION if zh else EN_SECTION).format(rows=rows.rstrip("\n"), n=n[0])
        anchor = "\n## 组件与结论" if zh else "\n## Components"
        if anchor in t:
            t = t.replace(anchor, sec + anchor, 1)
        else:
            t = t.rstrip("\n") + "\n" + sec
        p.write_text(t)
    vals = [v[0] for v in new.values()]
    inc = [new[k][0] / prev_zh[k] for k in new]
    print(cid, len(new), "params cumulative %.2f-%.2f increment %.3f-%.3f"
          % (min(vals), max(vals), min(inc), max(inc)))


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        cid, run_dir = arg.split("=", 1)
        emit(cid, run_dir)