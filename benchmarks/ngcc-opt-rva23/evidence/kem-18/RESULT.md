# Loong（kem-18）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（3/4 参数 pass：Loong256 = 2.60×、Loong384 = 2.93×、Loong512 = 2.88×；Loong128 = 2.40× below_target，如实记录；完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-18/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：165 成员、0.9MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/loong-1/`，板卡 k3-p213 `~/pqf-rva23-archive/loong-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Loong128 | pass | 2.40× | below_target |
| Loong256 | pass | 2.60× | pass |
| Loong384 | pass | 2.93× | pass |
| Loong512 | pass | 2.88× | pass |

## 组件与结论

- Loong 为模 Q=8191（2^13−1，梅森素数）的格 KEM，N=12/16/20/24，环乘用 negacyclic 矩阵表示 + 竖式 `poly_mul`（int16×int16→int32 累加，x^N=1 折叠）；哈希用 NGCC SM3。
- **向量化 poly_mul**（`asm/poly.S` `pqf_loong_mulacc`）：RVV `vwmul.vx`（e16→e32 宽化符号乘）条带化竖式累加 t[i+j] += a[i]·b[j]，折叠与 standard_mod（梅森归约）保留 C。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc/drng 的 sm3_bit_compress 委托 K3 硬件 SM3。
- Loong128（N=12）竖式规模小、SM3 占比相对低，2.40× 差 0.1× 如实记录 below_target；其余参数达标。
- 差分：完整 KAT 通过（4 参数）。