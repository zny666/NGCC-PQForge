# kem-07 BRQC — RVA23（K3 实测）RVV 优化

[English](README-en.md)

后端身份 `RVA23_Assembly`。BRQC 是秩度量码基 KEM，热点为 GF(2^m) 域算术（m=127/163/229）。

## 内核

| 文件 | 内容 |
|---|---|
| `rbc_elt_rvv.c` + `gf2_elt_rvv.inc` + `gf2_core_rvv.inc` + `asm/gf2.S` | 参考 `rbc_elt_ur_mul` 位串行移位-XOR（O(M·SIZE)）+ 朴素 (M-2) 步求逆 → zvbc 硬件无进位乘 `pqf_clmul_acc`（vclmul.vv/vclmulh.vv，64×64→128）+ Itoh-Tsujii 求逆链。`pqf_mul_raw`/`pqf_sqr_raw` 用 SIZE²/SIZE 次 clmul；稀疏模数折叠与全部序列化/采样 ABI 与参考逐字一致。 |

域大小由参数 rbc_elt.h 选择（RBC_127/163/229），单一通用胶水适配三参数。

## 验证

- 域运算差分：3 域 × 500 次 × 5 运算（mul/ur_mul/sqr/inv/reduce）共 7500 次逐位一致。
- 完整 KAT + 30×3 配对确认见证据目录。
