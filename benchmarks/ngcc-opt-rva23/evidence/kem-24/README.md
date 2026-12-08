# MORNING-Scabbard（kem-24）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（3/3 参数 target：scabbard128 = 3.30×、scabbard256 = 5.02×、scabbard512 = 8.45×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-24/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：150 成员、0.5MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/scabbard-1/`，板卡 k3-p212 `~/pqf-rva23-archive/scabbard-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| scabbard128 | pass | 3.30× | target |
| scabbard256 | pass | 5.02× | target |
| scabbard512 | pass | 8.45× | target |

## 组件与结论

- Scabbard 为 Kyber 类 KEM（SCABBARD_N=64/128/256），环乘用 Toom-Cook，`poly_TC_pointwise_acc` 做 9 个 N_SM_16×N_SM_16（16/32/64）u16 竖式乘；哈希用 NGCC SM3。
- **向量化 mul16**（`asm/poly16.S`）：RVV e16 m4（VLMAX 64）`vmul.vx` 条带化 NxN 竖式乘加（acc[i+j] += a[i]·b[j]），N_SM_16=16/32/64 单 chunk 处理；9 个 Toom-Cook 积各调一次。N 越大收益越大（512: 8.45×）。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc/drng 的 sm3_bit_compress 委托 K3 硬件 SM3。
- 各参数 poly.c 其余函数不同，按参数分派 poly_rvv_<param>.c（仅替换 pointwise_acc）。
- 差分：完整 KAT 通过（修正了固定 16 宽内核在 N_SM_16=32/64 时的正确性，及单胶水误用他参数 poly.c 的问题）。
