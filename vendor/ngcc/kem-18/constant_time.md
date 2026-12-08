# 常数时间审查：LoongKEM

[English](constant_time-en.md)

秘密噪声向量、恢复的消息、拒绝种子及共享秘密属于秘密。公钥、密文、长度及模数常量属于公开信息。此处依据 Loong128 参考 C 实现；其他参考参数集使用逐字节相同的 `poly.c`，`KEM_Loong.c` 仅在 Loong256 中有一个空格差异。未独立认证 Optimized 和 Additional 源码树。

`KEM_Loong.c:187-218` 将密文数据与秘密噪声向量相乘以解密，然后约减并解码。`KEM_Loong.c:264-304` 重新加密，通过固定长度 XOR 累积器及字节掩码选择回退共享秘密。所检查的封装层没有按私有系数或有效性结果执行的分支。但其调用的约减辅助函数存在此类分支：`standard_mod` 和 `central_mod`（`poly.c:39-51,67-75`）测试依赖秘密的中间值的符号、范围及是否为零；gcc 15.2.0 使用 makefile 的 `-O3 -march=native -fomit-frame-pointer` 时，在 `mat_mul` 和 `vector_central_modulo_q` 中保留 `poly.c:45,47` 测试的条件跳转。`poly.c` 无 `/` 或 `%` 运算符；模 `Q = 8191` 约减使用移位及掩码，该构建的 `poly.o` 和 `KEM_Loong.o` 无除法指令。

状态：仅对代表性路径进行源码筛查；本次审查未形成报告。
