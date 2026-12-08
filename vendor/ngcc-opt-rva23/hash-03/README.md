# hash-03 C Hash — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。nibble SPN 哈希（BigU-1536，384 nibble 状态，28 轮）。

## 内核（asm/gen_chash.py → asm/chash.S）
`pqf_chash_round(s[384], r)` 整轮向量化（e8）：两次 SBOX（16 项 vrgather，3×128 块 m4）；9 次行混合 vxor（m2）+ 6 行列常量；6 行×4 子轮 L/R（T1=L^R rotl P1 vrgather，L^=T1，R=rotr1(R^T1)，m1）；轮常数注入（标量）。胶水保留 state_from/to_bytes 与 sponge。

## K3 注意
m4 组基址须 4 对齐（SBOX 表用 v4）；vsetivli 立即数 ≤31。

## 验证
2×150=300 次差分逐位一致；完整 KAT + 30×3 确认 5.47×/5.49×（target）。
