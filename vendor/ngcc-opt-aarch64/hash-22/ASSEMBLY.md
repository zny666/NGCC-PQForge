# Pavelor 原生 AArch64 覆盖层

[English](ASSEMBLY-en.md)

`asm/aes.S` 实现精确的 24 轮、20 lane PAFF 调度。
每个 AES 加密轮依次为 `AESE(zero)`、`AESMC` 和与原始源密钥 lane 的 XOR。
全部下一轮 lane 写入 320 字节对齐栈缓冲后再替换当前状态。
lane 7 使用冻结轮常量 XOR lane 8，不执行 AES 轮。

`pavelor_asm.c` 保留参考初始化、位填充、在 rate 减一位处的额外填充置换和多块挤出。
支持的三个摘要长度为 512、768 和 1024 位。
叶函数仅使用调用者保存寄存器，要求 FEAT_AES，不使用 SVE 或 SM3。

使用 `tools/arm_optimization.py` 和本目录的 `implementation.json` 构建。
`test_assembly.py` 调用负责的 AES 哈希验证驱动；
参数与证据位置见 `../hash-35/ASSEMBLY.md`。

三个参数均在修正运行器的探索性 56 字节 API 测量中超过 3.5x 进阶目标。
协调后的正式验收另行进行。
