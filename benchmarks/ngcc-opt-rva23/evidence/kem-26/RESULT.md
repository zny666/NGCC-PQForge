# NSS-HQC（kem-26）RVA23 优化证据（最终确认）

[English](<RESULT-en.md>)

- **决定**：PROMOTE（4/4 参数 target：HQC-128 = 22.0×、HQC-256 = 30.2×、HQC-384 = 44.2×、HQC-512 = 58.8×，完整 KAT 通过）。
- **后端**：`RVA23_Assembly`（overlay：`vendor/ngcc-opt-rva23/kem-26/`）。
- **实测平台**：SpacemiT K3（k3-p213），VLEN=256，cpu2 绑核 @2.2GHz，kernel 6.18.3，Bianbu gcc 15.2.0，`CLOCK_MONOTONIC_RAW` 1 ns。RVA23U64 子集（缺 Zacas/Zabha/Zicclsm）。
- **基线**：`benchmarks/data/rva23/performance.json` 冻结 K3 参考模块（哈希逐一核对）。
- **确认运行**：`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，逐参数完整 KAT + 逐样本正确性 + 确定性公开输出校验；板上无其他计算负载。
- **归档**：完整证据包 163 成员、2.1MB，sha256 见 `archive.json`；宿主机 `~/pqforge-evidence-cache/rva23/hqc-1/`，板卡 k3-p213 `~/pqf-rva23-archive/hqc-1/`。

## 结果（端到端墙钟加速比，确认运行）

| 参数 | KAT | e2e | 状态 |
|---|---|---:|---|
| HQC-128 | pass | 22.0× | target |
| HQC-256 | pass | 30.2× | target |
| HQC-384 | pass | 44.2× | target |
| HQC-512 | pass | 58.8× | target |

## 组件与结论

- **环乘法**：参考 `ring_mul_by_sparse` 逐 (i,j) 位对 O(N²) 位运算 → 对 sparse 每个置位 XOR dense 的一次循环旋转（同一 GF(2)[x]/(x^N-1) 卷积，O(weight·N/64) 字运算）。`pqf_ring_rot_xor` RVV e64 漏斗移位-XOR；sh==0 单独路径（RVV 移位按 log2(SEW) 掩码，64 位左移会混叠为 0）。N=29443/54493/122579/217901。
- **Reed-Muller 译码**：参考 `rm_decode_symbol` 对 256 符号 ×128 点 ×MULT 重复 → 折叠 MULT 重复为 128 点软向量 + 快速 Walsh-Hadamard 变换（O(128·7)）一次得到全部 256 个 RM(1,7) 符号相关。`pqf_fht128`：len=1,2,4 标量蝶形，len=8,16,32,64 RVV e32 vadd/vsub。符号=(i<<1)|(h[i]<0)，平局取最低符号与参考严格 > 一致；可靠度=max|h|。
- **热点随参数变化**：HQC-128 以 RM 译码为主（FHT 前 ring_mul 优化仅 2×，加 FHT 后 22×）；HQC-512 以 O(N²) 环乘法为主（58.8×）。
- 差分验证：环乘法 60 次（权重 66/100/全随机）+ RM 译码 2000 次随机码字（符号+可靠度）逐位一致。
