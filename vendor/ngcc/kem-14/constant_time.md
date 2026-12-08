# 常数时间审查：DTRU

[English](constant_time-en.md)

NTRU 私有多项式 `fhat`、恢复的消息、拒绝值 `z` 及共享秘密属于秘密。密文、公钥、长度及模数属于公开信息。此处跟踪 DTRU-Light 参考实现；不据此认证 768/1536 及优化代码。

`KEM_AlgorithmInstance.c:100-150` 使用 `sk` 解密，重新加密，以 OR 累积密文差异，并用位掩码选择回退秘密。`dtru.c:52-70` 在解码前进行私有多项式乘法。KEM 在 `KEM_AlgorithmInstance.c:150` 返回失败位；这是显式有效性结果，本身不证明私有系数被暴露。所检查的 PKE 主体在源码中没有按秘密多项式执行的分支。重新加密调用 `poly_encode_compress`，用常量 `DTRU_Q` 除依赖秘密的值 `hr + e + ((q+1)/2)w`（`poly.c:160`）；gcc 15.2.0 在 Makefile 的 `-O2` 及 `-O3` 下将其编译为乘法，在 `-Os` 下编译为 `idiv`。`ntt.c` 和 `reduce.c` 在 `-O0`、`-O2`、`-O3` 和 `-Os` 下编译均不含除法指令。

状态：在代表性 PKE/KEM 调用链中未额外确认依赖秘密的查表或分支；此次有限审查未形成报告。本说明不评估 `report.md` 中独立的长度处理问题。
