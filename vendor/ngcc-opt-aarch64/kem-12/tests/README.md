# CTL 验证

[English](README-en.md)

CTL-3329-2048 启用新多项式路径。
两个较小参数集保留原始 kem3329 实现。

`differential.py --work FRESH_CACHE_DIRECTORY --execute`
对照原始标量函数检查汇编/胶水：卷积、模 2^64 Karatsuba、
全一卷积和原地输出、有符号宽乘、尾长度、保护区、模运算别名、
分配失败和精确解码位串。

`protocol.py --baseline BASELINE_MODULE_ROOT --optimized OPTIMIZED_MODULE_ROOT
--output FRESH_CACHE_DIRECTORY` 比较全部 KEM 字节与长度、
种子重置、损坏密文、短密文和返回码。

三个被测模块均通过完整冻结 KAT、协议比较和叶函数 ABI 保持。
选定的最大模块与已验证模块字节完全一致。
Karatsuba 使用 96 KiB 调用局部栈工作区；原生验证进程的栈额度为 8176 KiB。
使用者必须为该工作区提供足够栈空间。

串行配对测量使用 10 样本 × 3 批次。
战役缓存 `round2-resume/kem-12/` 保留原始配置、
全部尝试、构建收据、完整 KAT、协议字节和计时样本。
