# Loong（kem-18）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（4/4 参数 pass：Loong128 = 2.61×、256 = 2.51×、384 = 2.99×、512 = 2.84×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-18/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：167 成员、0.9MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/loong-2/`，板卡 k3-p212 `~/pqf-rva23-archive/loong-2/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| Loong128 | pass | 2.61× | pass |
| Loong256 | pass | 2.51× | pass |
| Loong384 | pass | 2.99× | pass |
| Loong512 | pass | 2.84× | pass |

## 组件与结论

- Loong 为模 Q=8191（2^13−1，梅森素数）格 KEM（N=12/16/20/24），环乘用 negacyclic 矩阵 + 竖式 poly_mul，哈希用 NGCC SM3。
- **向量化竖式环乘**（`asm/poly.S` `pqf_loong_mulacc`）：`vwmul.vx`（e16→e32 宽化符号乘）条带化累加 t[i+j] += a[i]·b[j]。
- **向量化梅森归约折叠**（`asm/fold.S` `pqf_loong_fold`）：negacyclic 折叠 c[i]=standard_mod(t[i]−t[i+N]) 的分支化梅森归约（|x|、两次 (a>>13)+(a&0x1FFF)、条件减 Q、符号修正）改为 e32 无分支向量（vmax 取绝对值、vmsgeu/vmsne 掩码、vrsub 符号修正、vnclip 窄化）。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc/drng sm3_bit_compress 委托 K3 硬件 SM3。
- **组件剖面核实（pcprof）**：Loong128 优化前 SM3 占 **~38%**（pqf_sm3_hw_compress 21% + sm3_bit 17%）、矩阵/竖式 ~46%。**修正此前「SM3 占比相对低」的推断——SM3 实为显著占比（已硬件化）；剩余瓶颈为矩阵运算中的标量 standard_mod。** 向量化折叠归约后 Loong128 由 2.40× below_target 提升至 2.61× pass，全 4 参数达标。
- 差分：完整 KAT 通过（4 参数；修正了折叠内核 c 游标在 N>16 双 chunk 时的步进错误）。
