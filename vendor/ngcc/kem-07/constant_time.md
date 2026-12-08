# 常数时间审查：BRQC

[English](constant_time-en.md)

PKE 私钥 `y`、解码消息 `m`、回退值 `sigma` 和共享秘密均为秘密数据。密文和嵌入的公钥是公开数据。本次审查追踪 BRQC-128；其他参考参数集中也存在相同解码器模式，且全部三个级别的优化目录中，`gabidulin.c`、`qpoly.c`、`parsing.c` 和 `rbc_vec.c` 均逐字节相同。这是源码级审计，并非经过测量的远程攻击。

`src/kem.c:214` 用 `sk` 解密；`src/brqc.c:277-288` 计算字 `v-u*y` 并调用 Gabidulin 译码。`src/gabidulin.c:185-201` 从该字的差异值派生主元 `next`，并使用它读写 `u0[next]` 和 `u1[next]`。这些内存地址取决于私钥处理。`src/qpoly.c:580`（`rbc_qpoly_left_div2`，在 `gabidulin.c:272` 调用）包含依赖次数的解码器循环；第 509 行的循环属于解码器未调用的 `rbc_qpoly_left_div`。译码前，`brqc.c:276` 在每次解封装时从秘密种子重新采样 `x` 和 `y`（`src/parsing.c:54-78`）：采样器根据种子派生的每个位置及系数比特分支（`src/rbc-127/rbc_vec.c:268,287,290`），并通过拒绝循环抽取支撑（`rbc_vec.c:184`）。`src/kem.c:228-254` 中的最终重加密比较和回退选择使用掩码，不是此发现的来源。公开参数和长度检查也不在秘密泄漏主张的范围内。

未展示完整密钥提取或远程计时测量。源码级见证是调用链 `kem.c:214` → `brqc.c:277-288` → `gabidulin.c:185-201`；限定范围的发现见 `report.md`。
