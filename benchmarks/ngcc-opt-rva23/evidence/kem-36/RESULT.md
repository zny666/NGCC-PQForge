# TRIKE（kem-36）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（1/4 参数达标：TRIKE-5 = 2.93× pass；TRIKE-2/7/9 = 1.58/1.33/1.94× below_target，如实记录；完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-36/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：168 成员、2.0MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/trike-1/`，板卡 k3-p212 `~/pqf-rva23-archive/trike-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| TRIKE-2 | pass | 1.58× | below_target |
| TRIKE-5 | pass | 2.93× | pass |
| TRIKE-7 | pass | 1.33× | below_target |
| TRIKE-9 | pass | 1.94× | below_target |

## 组件与结论

- TRIKE 为 GF(2)[x]/(x^r−1) 环乘码基 KEM（r=15581/32987/62981/103043，校验重量 D=35/55/83/111，比特翻转迭代 7）。
- **向量化 gf2x 竖式乘法**（`asm/gf2.S` `pqf_gf2x_schoolbook`）：对每个 i 以 zvbc `vclmul.vx`/`vclmulh.vx` 一次处理一个 e64 m2 chunk 的 b，lo/hi 异或累加到 r[i+j]/r[i+j+1]，避免逐乘积调用开销；Karatsuba 阈值 n64≤1→≤8（参考阈值 1 产生 3^log2(n) 个叶子）。`gf2x_mul` 去除每次调用的 aligned_alloc + 全缓冲 preclear（改栈数组，Karatsuba 先写后读）；TRIKE-5/7/9 字节↔字转换改 memcpy（LE 位等价，仅清零填充字节）。
- **解码器**：calc_upc_block 的 `%PARAM_R` 改无分支条件减（常量模已被编译器强度削减，收益有限）。
- **分操作收益**：keygen（gf2x_inv 环乘主导）~9×、encaps ~3×。**decaps 由比特翻转解码器 calc_upc_block 主导**（稀疏校验位 gather+计数，O(r·D·iter)），该位级 gather 在 K3 难以高效向量化（索引 gather 慢，见平台 quirks），故端到端受限。TRIKE-5 因环乘占比相对最高而达标；其余如实记录 below_target。
- 差分：4 参数 × 40 次 gf2x 差分（含栈毒化 0xFF 捕获未初始化字节）逐位一致；完整 KAT 通过。
- **剩余优化点**：calc_upc_block 可用比特切片累加（7 个位平面 ripple-carry + 循环 funnel 移位）向量化，预估 ~6×，但实现复杂，未在本阶段落地。
