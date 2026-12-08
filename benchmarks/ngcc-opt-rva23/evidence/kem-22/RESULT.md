# Mithril（kem-22）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（3/3 参数 pass：Mithril-128 = 3.08×、Mithril-256 = 3.11×、Mithril-512 = 3.16×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-22/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：146 成员、0.5MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/mithril-1/`，板卡 k3-p213 `~/pqf-rva23-archive/mithril-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Mithril-128 | pass | 3.08× | pass |
| Mithril-256 | pass | 3.11× | pass |
| Mithril-512 | pass | 3.16× | pass |

## 组件与结论

- Mithril 为 Ring-LWR KEM（RRLWR_N=128，u16 系数 mod 2^13），环乘用 Toom-4，基例为 32×32 Karatsuba（`karatsuba32_simple_u16`，~576 标量乘）；哈希用 NGCC SM3。
- **向量化 mul32**（`asm/poly32.S`）：以 RVV e16 m2 `vmul.vx`（32 lane）替代 Karatsuba 基例——每 i 一次 32 宽乘加（out[i..i+31] += a[i]·b），128 向量指令 vs ~576 标量乘 + 千余加法。Toom-4 折叠/插值保留 C（gcc 自动向量化点式 u16 循环）。
- **硬件 SM3**（`asm/sm3.S → _shared/sm3/hw_compress.S`）：auxfunc 的 sm3_bit_compress 委托 K3 硬件 SM3（NGCC 变体）。
- 差分：完整 KAT 通过；mul32 与参考 Karatsuba 基例数学等价（u16 回绕乘）。
