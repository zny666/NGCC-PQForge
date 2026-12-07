# TSUOV（sign-31）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（TSUOV_512 = 2.62× pass；TSUOV_128 = 2.04×、TSUOV_256 = 2.22× 诚实归档 below_target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/sign-31/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（sha256 逐一核对）。
- **确认运行**：`--qualify --samples 8 --batches 3 --workers 1`（未绑核，与 Galas 确认运行并行；逐样本正确性 + 完整 KAT）。
- **归档**：146 成员、736KB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/tsuov-1/`，板卡 k3-p212 `~/pqf-rva23-archive/tsuov-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| TSUOV_128 | pass | 2.04× | below_target |
| TSUOV_256 | pass | 2.22× | below_target |
| TSUOV_512 | pass | 2.62× | pass |

## 组件与结论

- TSUOV 为 UOV 变体（q=31），核心为 GF(31) 矩阵/向量乘法 + ICCS SM3 transcript 哈希。
- **墙钟剖面（pcprof）**：参考 SM3 compress 占 **65.6%**，矩阵乘 dot 积占次要。
- **硬件 SM3**（`asm/sm3.S` → `_shared/sm3/hw_compress.S` `pqf_sm3_hw_compress`，zvksh 草案 vsm3c/vsm3me 编码，K3 可执行）：替代逐轮标量 SM3 compress，与 BAG/Loong 共用已验证内核。
- **dot4 向量化**（`asm/dot4.S` `pqf_tsuov_dot4`）：4 路 uint8 点积用 `vwmulu.vv`（e8→u16）+ `vredsum.vs` 归约。短点积标量本就高效，dot4 收益有限；主要收益来自硬件 SM3。
- 差分：dot4 对 2000 组随机输入逐位一致；完整 KAT 通过（3 参数）。
- 512 参数 SM3 占比最高，故收益最大（2.62× pass）；128/256 矩阵乘占比相对更高，端到端 2.0–2.2×（below_target，诚实归档）。
