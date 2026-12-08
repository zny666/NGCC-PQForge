# kem-13 DKEM — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。Ding/Kyber 风格 NTT（Montgomery fqmul + Barrett）。

## 内核（asm/gen_ntt.py → asm/ntt.S）
- 前向 CT：t=fqmul(zeta,r[j+len]); r[j+len]=r[j]-t; r[j]=r[j]+t（int16 回绕），zeta 自索引 1 升序。
- 逆 NTT GS：r[j]=barrett(t+r[j+len]); r[j+len]=fqmul(zeta,r[j+len]-t)，zeta 自 LEN-1 降序（gs_small 用负 stride vlse16）；末乘 f。
- Montgomery：vmul/vmulh+QINV+无符号借位掩码（mu）。Barrett：vwmul v=round(2^26/q), +2^25, >>26, narrow16, *q, sub。
- **DKEM-512（q=7681）前向在 len=64/8 层后额外全数组 Barrett**（int16 余量仅 ~4.3q），符号 `pqf_dke_ntt_512_7681_br`；DKEM-128/256（N=256,q=3329）无此步。
- 胶水 ntt_rvv.c 重命名 include 参考 ntt.c 取 DKE_zetas，按 DKE_N/DKE_Q 分派；DKE_basemul/reduce 保留参考。

## 验证
2 模式 × 300 次 × 2 变换差分逐位一致；完整 KAT + 30×3 确认见证据目录。

## 硬件 SM3（主要收益）
DKEM 端到端 ~65% 为软件 SM3（auxfunc.c/drng.c 的 static sm3_bit_compress，NGCC 变体 0x7a879d8a）。
`auxfunc_rvv.c`/`drng_rvv.c` 将其委托共享 K3 硬件 SM3（`asm/sm3.S` → `_shared/sm3/hw_compress.S`，5.6×）。
NTT 单独仅 ~1.05×（SM3 主导）；NTT+硬件 SM3 合计 2.19×/2.24×/3.07×（512 达标，128/256 below_target，剩余为 poly/采样/打包等分散开销）。
