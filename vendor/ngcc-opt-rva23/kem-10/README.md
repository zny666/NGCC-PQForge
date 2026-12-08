# kem-10 C-Multi-UR-AG — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。热点为 GF(2^m) 域乘法（m=79/127/181），q-多项式与矩阵运算皆基于此。

## 内核
- `rbc_elt_rvv.c`：重命名 include 参考 rbc_elt.c，四个乘积入口改用 RVV zvbc 无进位乘（`field_rvv.inc` + `asm/gf2.S` → `_shared/gf2/clmul.S`）。
- reduce/求逆调度/nth_root/ABI 逐字保留参考。qpoly/rbc_mat 随域乘法加速自动获益。

## 验证
3 域 × 500 × 5 运算 = 7500 次差分逐位一致；完整 KAT + 30×3 确认 38.6×/55.7×/21.1×（target）。
