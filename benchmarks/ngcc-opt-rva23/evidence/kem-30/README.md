# PolarLAC（kem-30）RVA23 优化证据（首次确认）

- **决定**：部分 PROMOTE（2/5 参数达标：POLARLAC-512 = 2.742×、POLARLAC-512-Star = 2.603×，均 pass；POLARLAC-128/256/Light 探索运行 2.14–2.23× 未达标，继续优化中，暂不列入采用表）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-30/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验；板上无其他计算负载。
- **归档**：完整证据包 130 成员、0.65MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/polarlac-1/`，板卡 k3-p212 `~/pqf-rva23-archive/polarlac-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| POLARLAC-512 | pass | 2.742× | pass |
| POLARLAC-512-Star | pass | 2.603× | pass |

探索运行（未确认，供后续迭代参考）：POLARLAC-128 2.226×、POLARLAC-256 2.138×、POLARLAC-Light 2.153×。

## 组件与结论

- **NTT/invNTT**：SEW16 Montgomery 借位技巧内核（q=257/769，N=256/512/1024，不完整变换 minlen 2/4/8），len≤8 层跨块 strided 向量化；int16 回绕语义与参考逐位一致。
- **点积/伴随**：2×2（N=256）、4×4（N=512）、8×8（N=1024）Karatsuba base_mul 全向量化；8×8 用栈 spills + 寄存器回收（按 i 分组配对序）；伴随精确反序 + vrgather。
- **SM3**：共享硬件压缩（草案编码）+ 包装字访问特化（bswap32 输出/长度字，保留参考 `(block_num>>32)<<9` 长度语义）。
- **FFT 不采用**：RVV combine 内核单独微基准 1.74×，但参考 FFT 在上下文中 gcc 代码生成更优，整体仅 1.02–1.04×（递归/调用开销与 mul_tw 高 ILP）；内核与验证记录存 `_shared/fft/`。
- 差分验证：5 参数 × 1600 次全 int16 域随机试验（NTT/intt/点积/伴随/拒绝分数）+ SM3 包装 900 次全部逐位一致。
- K3 quirks 见 `docs/rva23-optimization.md`。