# BAG-Piglet（kem-04）RVA23 优化证据（最终确认）

[English](<README-en.md>)

- **决定**：PROMOTE（4/4 参数达标：bag_piglet_128 = 2.81×、256 = 3.29×、384 = 3.24× pass，512 = 4.05× target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-04/`）。
- **实测平台**：SpacemiT K3（k3-p212），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：166 成员、0.9MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/bag-2/`，板卡 k3-p212 `~/pqf-rva23-archive/bag-2/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| bag_piglet_128 | pass | 2.81× | pass |
| bag_piglet_256 | pass | 3.29× | pass |
| bag_piglet_384 | pass | 3.24× | pass |
| bag_piglet_512 | pass | 4.05× | target |

## 组件与结论

- BAG-Piglet 为 Gabidulin 秩度量码基 KEM，域乘 over GF(2^m)（rbc_elt），哈希用 NGCC SM3。
- **zvbc 无进位乘域乘**（`asm/gf2.S → _shared/gf2/clmul.S`）：rbc_elt_mul 的比特串行乘 → clmul。
- **硬件 SM3**（`asm/sm3.S`）：auxfunc 的 sm3_bit_compress 委托 K3 硬件 SM3。
- **组件剖面核实（pcprof）**：bag_piglet_128 优化前 `sm3_bit_compress`（软件 SM3）占 **35.5%**、`rbc_elt_reduce` 占 **33.3%**、clmul_acc 仅 10.2%。**修正此前「端到端由其他运算主导」的含糊归因——实为软件 SM3 + 域归约主导。** 加入硬件 SM3 后 128 由 2.08× below_target 提升至 2.81× pass，全 4 参数达标。
- 剩余优化点：rbc_elt_reduce（迭代 gf2 折叠，~33%）尚未向量化，可进一步探索。
- 差分：完整 KAT 通过（4 参数）。
