# 原生 AArch64 覆盖层

[English](design-en.md)

算术在 asm/permutation.S 中实现。胶水保留参考 API 和填充语义。
通过 hash-09/tests/generate.py 复现生成的源码。共享源码保持不变。
