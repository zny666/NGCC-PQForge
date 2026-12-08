# hash-24 QuantaSylva — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。ChaCha 风格 ARX 哈希。

## 内核（asm/gen_qsh.py → asm/qsh.S）
- `pqf_qsh_galong64/32`：G_along 16 四元组并行四分之一轮。axis0 连续块，axis1 stride-4。w=64 e64 m4 vror.vi；w=32 e64 加载+移位旋转+掩码。
- `pqf_qsh_plane`：apply_plane 字置换 vrgather（分两个 32 字半区，e64 m8 VLMAX=32）。
- 胶水 qsh_rvv.c 保留 E3/R3/F3/sponge，置换索引表 pqf_qsh_idx[2][2][64]。

## 验证
3×150=450 次差分逐位一致；完整 KAT + 30×3 确认 2.12×/2.63×/2.59×（768/1024 达标，512 below_target）。
