# 常数时间审查：BRA

[English](constant_time-en.md)

PKE 私钥 `y`（从 `sk` 恢复）、解码消息 `m`、回退值 `sigma` 和共享秘密均为秘密数据。密文和嵌入的公钥是公开数据。本次审查追踪 BRA-128；BRA-256/512 复制了同一解码器，且全部三个级别的优化目录中，`augmented_gabidulin.c`、`qpoly.c`、`parsing.c` 和 `rbc_vec.c` 均逐字节相同。该发现是源码级泄漏追踪，不是已展示的密钥恢复攻击。

`src/kem.c:214` 用 `sk` 解密密文，`src/bra.c:277-288` 形成 `v-u*y` 后执行增广 Gabidulin 译码。在 `src/augmented_gabidulin.c:184-205` 中，主元 `next` 由解码字的差异值计算得到，随后直接用于 `u0[next]` 和 `u1[next]` 的读写。因此，内存地址可能取决于接收方秘密及所选择的密文。`src/qpoly.c:580`（`rbc_qpoly_left_div2`，在 `augmented_gabidulin.c:272` 调用）也在解码器中间值上执行依赖次数的除法循环；第 509 行的循环属于解码器并未调用的 `rbc_qpoly_left_div`。译码前，`bra.c:276` 在每次解封装时从秘密种子重新采样 `x` 和 `y`（`src/parsing.c:54-78`）：采样器根据种子派生的每个位置及系数比特分支（`src/rbc-67/rbc_vec.c:268,287,290`），并通过拒绝循环抽取支撑（`rbc_vec.c:184`）。相比之下，`src/kem.c:228-254` 的最终密文比较和回退选择使用固定长度的 OR 累加器和掩码。

本次审查不声称主元追踪足以恢复密钥，也不声称网络计时通道可被利用。源码级见证是调用链 `kem.c:214` → `bra.c:277-288` → `augmented_gabidulin.c:184-205`；独立发现见 `report.md`。
