# Wish 原生 AArch64 覆盖层

[English](ASSEMBLY-en.md)

`asm/aes.S` 使用零密钥 `AESE` 后接 `AESMC`，计算四个独立无密钥 AES 加密轮。
`wish_asm.c` 保留冻结填充、常量、混合索引、块号 tweak、容量前馈和摘要提取。
支持 Wish512 和 Wish1024。

汇编为仅使用调用者保存寄存器的叶函数；
库构建要求原生 AArch64 和 FEAT_AES，无需 SVE 或 SM3。
`tools/arm_optimization.py` 读取 `implementation.json`。

`generate.py` 从冻结参考源码机械派生这三个负责的 AES 哈希覆盖层。
它还生成 Pavelor 的固定置换调度和 Garnet 的寄存器驻留轮。
不得在构建或测量期间运行；任何源码改动后重新生成构建收据。

`test_assembly.py` 接受 `--baseline`、`--optimized`、`--harness`、`--output`、
`--workers` 和可选 `--id`。它记录每个输入及两个摘要，测试直至 2048 的全部位长、
rate/缓冲边界及非对齐输入输出，并验证输入不可变性和输出哨兵。
未指定 `--differential-only` 时运行全部冻结 KAT 文件；
账本含长消息或百万次迭代向量时使用 `--full`。
账本摘要基于测试框架的规范文本格式，不是原始文件摘要。

证据位于工作区外：
`/Users/bytedance/Library/Caches/pqforge-arm-optimization/aes-hashes/`.
最新配对运行为 `paired-new-runner/`，完整正确性为 `full-validation-final/`，
编译模块与收据为 `final-build/`，完整交付归档为 `delivery/`。

修正的哈希运行器将实际摘要纳入公开校验和。
早期 `exploratory-v1` 至 `exploratory-v4` 使用旧校验和行为，
属于历史调优数据，不作为最终验收证据。
最终配对运行使用 56 字节消息、五个交替批次、每批 300 样本、
一个工作进程，不绑核。它属于探索运行，并非协调后的 `--qualify` 运行。
Wish 两个参数均超过 3.5x 目标。
