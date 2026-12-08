# 原生 AArch64 覆盖层

[English](design-en.md)

算术在 asm/permutation.S 中实现。胶水保留参考 API 和填充语义。
使用本候选的 tests/generate.py 复现汇编，不使用共享的历史生成器。
非线性层提取公共乘积，通过逻辑寄存器重命名传递输出。
Theta 在状态更新前批量执行独立旋转。pqf_f1600 ABI 保持不变。
仅由父进程执行的原生差分、完整 KAT 和验收命令见 tests/README.md。
独立原生模型、API/重叠/ABI 差分及全部冻结 KAT 族均通过。
串行 256 次重复、30x3 测量在四个参数上显示 1.789–1.819x 端到端收益。
