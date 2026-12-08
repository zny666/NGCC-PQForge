# 常数时间审查：C-Multi-UR-AG

[English](constant_time-en.md)

从 `sk` 重构的 PKE 私钥、解码消息 `m`、回退值 `sigma` 和共享秘密均为秘密数据。密文矩阵、盐和嵌入的公钥是公开数据。本次审查追踪 128 比特参考路径；256/512 比特源码也具有该解码器结构，且全部三个级别的优化目录中，`augmented_gabidulin.c`、`qpoly.c`、`parsing.c` 和 `rbc_mat.c` 均逐字节相同。这是源码级审计，并非远程攻击测量。

`src/kem.c:209-213` 使用 `sk` 解封装；`src/cmultiurag.c:248-257` 使用秘密 PKE 矩阵计算一个字并调用增广 Gabidulin 译码。`src/augmented_gabidulin.c:185-201` 从差异值选择主元 `next`，并将其用作 `u0[next]` 和 `u1[next]` 读写的地址。`src/qpoly.c:580`（`rbc_qpoly_left_div2`，在 `augmented_gabidulin.c:272` 调用）包含依赖次数的解码器循环；第 509 行的循环属于解码器未调用的 `rbc_qpoly_left_div`。译码前，`cmultiurag.c:244` 在每次解封装时从秘密种子通过 `rbc_mat_set_random_from_support` 重新采样 `X` 和 `Y`（`src/parsing.c:48-61`），该函数根据种子派生的位置及系数比特分支，并使用种子派生的位置索引 `o[r][c]`（`src/rbc-79/rbc_mat.c:154-174`）。这些是秘密派生控制流／内存访问候选点。最终重加密比较和掩码回退选择与解码器泄漏是不同问题；畸形密文崩溃已在 `report.md` 单独报告。

未展示密钥恢复路径或远程通道。源码级见证是调用链 `kem.c:209-213` → `cmultiurag.c:248-257` → `augmented_gabidulin.c:185-201`。
