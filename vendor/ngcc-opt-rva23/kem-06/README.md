# kem-06 BRA — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。BRA 是秩度量码基 KEM，热点为 GF(2^m) 域乘法（m=67/83/127）。

## 内核
- `rbc_elt_rvv.c`：重命名 include 参考 rbc_elt.c（保留 reduce/求逆调度/采样/序列化），四个乘积入口（mul/sqr/ur_mul/ur_sqr）改用 RVV zvbc 无进位乘。
- `field_rvv.inc`：ur_mul/ur_sqr 用 `pqf_clmul_acc`（schoolbook SIZE²/SIZE 次 clmul）+ 参考 reduce；inv/nth_root 保留参考调度。
- `asm/gf2.S` → `_shared/gf2/clmul.S`：`vclmul.vv`/`vclmulh.vv`（64×64→128）。

## 验证
3 域 × 500 × 5 运算 = 7500 次差分逐位一致；完整 KAT + 30×3 确认 33.4×/42.8×/62.0×（target）。
