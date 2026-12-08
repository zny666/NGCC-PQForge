# hash-27 Vedak — RVA23（K3 实测）整轮 SPN 向量化

[English](README-en.md)

后端身份 `RVA23_Assembly`。Vedak 为 40 字（u64，320 字节）状态、40 轮 SPN 置换海绵哈希；三参数（512/768/1024）共用同一置换，仅速率/容量不同，单胶水覆盖。

## 内核（asm/gen_vedak.py → asm/vedak.S）
- `pqf_vedak_sbox(state)`：S 盒 nibble-wise（P4v 4 位置换），16 项 vrgather 替代 256 项逐字节查表，e8 条带化 320 字节。
- `pqf_vedak_linear(state)`：apply_L 每列 10×10 GF(2) 异或矩阵；状态行 = 连续 4 字 e64 m1 向量，10 行 vxor 子集一次处理 4 列。
- `pqf_vedak_perm(state)`：apply_P 行内字置换 PI（e64 vrgather）+ ALPHA 条件 swap32（掩码 vror64 by 32，tu/mu）+ RHO×4 rotr32 半字（e32 vror，zvbb）。

## 胶水（vedak_rvv.c）
apply_S/L/P → 汇编；apply_AC 与 vedak_p40 轮循环保留 C。逐比特 MSB-first 填充改 memcpy+末字节掩码（位等价）；load64_be/store64_be 改 memcpy+bswap64（LE 主机）。

## K3 注意
vsetivli 立即数 ≤31；e64↔e32 重解释做半字旋转；掩码 swap 用 tu,mu 保持非活跃 lane。

## 验证
3 参数 × 300 次差分（含非字节对齐位长、随机消息、越界守卫）900 次逐位一致；完整 KAT + 30×3 确认 2.91×/2.95×/2.89×（pass）。
