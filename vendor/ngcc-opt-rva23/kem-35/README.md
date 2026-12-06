# kem-35 Scloud+ — RVA23（K3 实测）RVV 优化

后端身份 `RVA23_Assembly`。实测平台 SpacemiT K3（VLEN=256，RVA23U64 子集）。
基线为 `benchmarks/data/rva23/performance.json` 冻结的 K3 参考模块。

## 内核

| 文件 | 内容 | 适用参数 |
|---|---|---|
| `asm/matrix.S` | `pqf_scloud_rvv_dot8`（8 列点积，8 累加器 k 向量化）、`pqf_scloud_rvv_dotn`（任意列数，k 外层单累加器）、`pqf_scloud_rvv_sa`（广播乘加，mbar 运行时）、`pqf_scloud_rvv_sb`（运行时 nbar 分块） | 全部 15 参数 |
| `matrix_rvv.c` | 矩阵胶水：A 行生成保持参考家族哈希；uint16 回绕累加与 mod 2^10 同余（2^10 \| 2^16），与参考语义逐位一致 | 全部 |
| `aes_word.c` | Te0-3 字表 AES-128 CTR（2 块交织 ILP），sbox/密钥扩展逐字保留参考语义；Te 表由参考 sbox 生成并经 2000 随机列 MixColumns 差分验证 | AES 家族 5 参数 |
| `asm/sm3.S` | SM3 8 路并行压缩（e32 8 lane，zvbb vror，全展开 64 轮，寄存器重命名消除移动）；**轮常数 T16..63 = 0x7a879d8a（参考变体，非标准 0x7a8799a9）** | SM3 家族 5 参数 |
| `sm3_xof_rvv.c` | 行 XOF：seed‖row_le32‖ct_be32 单块消息，counter 块独立 → 8 个连续 counter 并行压缩；include 技巧保留 portable 适配器其余函数 | SM3 家族 |

SHAKE 家族暂未优化（参考 Keccak 已较快，基线 ~3.9ms，端到端 2.5× 门槛需连同采样/打包一起优化，列为后续工作）。

## VLEN 假设

全部内核 `vsetvli` 驱动、VLEN 无关（SEW=16/32，LMUL=1）；在 VLEN 128/256/512 下功能正确。
K3 实测 VLEN=256：dot8/sa 用 16 lane，SM3 用 8 lane。

## K3 密码指令约束

- `/proc/cpuinfo` 宣称 zvkned/zvksh/zvknha/zvksed，但用户态实测：
  - `vaesem/vaesef/vaesdf/vaeskf1`（zvkned）与标量 `aes32esmi/aes32esi`（zkned 编码）：**SIGILL**（模块/KAT 上下文）；孤立探针中 vaesem 偶尔可执行，行为不一致，疑与 vtype 状态相关 —— **不依赖**。
  - `vsm3me/vsm3rnds2`（zvksh）、`vsha2ms`（zvknha）：**SIGILL**。
  - `vaesz.vs`（纯 XOR）与 **zvbb 全部（vror/vrol/vwsll/vbrev）：可用**。
- 板上 OpenSSL AES-128-CTR ~2.8GB/s 来自字表 C 实现（libcrypto 中 aes32/vaes 编码为未派发路径）。
- 结论：AES 走字表（已验证 3.5-4.3×），SM3 走 RVV 8 路软件压缩（zvbb 旋转），Keccak 可用 zvbb。
- **march 教训**：必须保留板端 gcc 默认 march（含 zvl256b）与 `-mtune=spacemit-x100`；手写精简 march 曾使 AES 生成路径慢 2 倍（工具现自动探测编译器默认值并追加密码扩展）。

## 验证与测量

- 每参数：完整 KAT（ngcc_kat，冻结清单）+ 配对测量（30 样本×3 批次，AB/BA 交替，--cpu 2 绑核 2.2GHz）。
- 最终性能见 [完整表](../../../benchmarks/ngcc-opt-rva23/COMPARISON.md)。完整确认与中间验证材料保存在工作区外缓存，采用前以 `--qualify` 串行确认。
