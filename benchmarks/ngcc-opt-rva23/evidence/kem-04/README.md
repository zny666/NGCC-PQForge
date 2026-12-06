# BAG-Piglet（kem-04）RVA23 优化证据（最终确认）

- **决定**：PROMOTE（3/4 参数达标：bag_piglet_256 = 2.86×、384 = 2.55×、512 = 2.51× pass；bag_piglet_128 = 2.08× 如实记录 below_target，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-04/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，完整 KAT + 逐样本正确性 + 确定性公开输出校验。
- **归档**：162 成员、0.9MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/bag-1/`，板卡 k3-p213 `~/pqf-rva23-archive/bag-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| bag_piglet_128 | pass | 2.08× | below_target |
| bag_piglet_256 | pass | 2.86× | pass |
| bag_piglet_384 | pass | 2.55× | pass |
| bag_piglet_512 | pass | 2.51× | pass |

## 组件与结论

- **GF(2^m) 域乘法/平方**：参考 RISC-V 走位串行移位-XOR 乘法（m 轮）与字节查表平方 → zvbc 无进位乘累加 `pqf_clmul_acc`（共享 `_shared/gf2/clmul.S`）。m=47/79/103/131（limb 1/2/2/3）。raw[2*SIZE] 缓冲后拷贝 UR 低字（与参考丢弃高字一致）。
- 通用模数折叠 reduce（rbc_modulus_exponents 表驱动）、求逆、采样/序列化 ABI 逐字保留参考。
- 差分：4 域 × 500 次 × 3 运算（mul/sqr/inv）共 6000 次逐位一致。
- **bag_piglet_128 below_target**：m=47 单 limb 域乘本身极快，端到端由其他运算主导，域乘优化收益有限（2.08×）。
