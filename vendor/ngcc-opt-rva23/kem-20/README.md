# kem-20 MAMBA-Frost — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。MAMBA-Frost 热点之一为 AES-128/256 ECB 加密（密钥扩展后的分组加密）。

## 内核
- `aes_rvv.c`：重命名 include 参考 aes_c.c（保留密钥扩展 schedule 布局、free），两个 ECB 加密入口改用 RVV zvkned。
- `asm/aes_ecb.S`：`pqf_aes128_ecb`/`pqf_aes256_ecb`，8 块/迭代（e32 m4），`vaesz.vs`（首轮密钥加）+ (Nr-1)×`vaesem.vs`（中间轮）+ `vaesef.vs`（末轮无 MixColumns）。AES-128 Nr=10（176B schedule），AES-256 Nr=14（240B schedule）。轮密钥以 e32 mf2 vl=4 加载，.vs 广播。

## 验证
AES 差分：200 次随机密钥/明文（含奇数/大块数 ≤200），AES-128+256 schedule 与 ECB 逐位一致。
完整 KAT + 30×3 确认见证据目录。

## 后续工作
矩阵算术（frost_macrify 的 uint16 点积/SHAKE 行生成/gemm）为另一热点，ARM 侧有 NEON 优化；
本轮先落地 AES（9/10 参数达标），矩阵/SHAKE 列为后续。

## 复核更新（向量化矩阵乘加）
pcprof 剖面证实 Frost-384 的 `frost_mul_add_sa_plus_e` 占 94.6%（AES 仅 1.15%，SHAKE 可忽略——修正旧归因）。128/192/256/384 走 MATERIALIZED 路径，其跨步 `A[j*N+i]` 点积重排为 k/j/i 序（A 行/out 行连续），内层用 `asm/macrify.S` `pqf_frost_muladd_row`（e16 m8 vmul.vx）。`frost_macrify_rvv.c` 经 includer（frostNNN.c/frostccNNN.c）替换接入。结果：10/10 target 16.7–27.1×（原 9/10，384 仅 2.43×）。
