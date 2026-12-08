# kex-01 ADKEX — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。与 DKEM 同源 Ding NTT + NGCC SM3。

## 内核
- `ntt_rvv.c` + `asm/ntt.S`：Ding NTT（Montgomery + Barrett）。ADKEX-512 前向**无**中间 Barrett（与 DKEM-512 不同），用 `pqf_dke_ntt_512_7681`（DKEM 用 `_br`）。
- `auxfunc_rvv.c`/`drng_rvv.c` + `asm/sm3.S`：软件 SM3 → 共享 K3 硬件 SM3（主要收益）。

## 验证
2 模式 × 300 × 2 变换 NTT 差分逐位一致；完整 KAT + 30×3 确认见证据目录。
