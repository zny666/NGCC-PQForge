# DTRU 算术覆盖层

[English](ASSEMBLY-en.md)

状态：源码就绪，尚未编译、验证和测量。不声明正确性或性能验收通过。
全部 12 个参数覆盖配置保留候选本地 SM3 桥接。

`asm/butterfly16.S` 包含继承的前向 Montgomery 蝶形。
`asm/arithmetic.S` 为非素数家族增加逆 radix-2、正逆 radix-3 和对角 Montgomery 子乘积，
并增加 Prime 辅助模数 radix-2/radix-3 和三次对角子乘积。
向量块使用八个 int16 或四个 int32 lane；
有界单 lane 尾处理奇数范围，避免过读。新例程为使用调用者保存寄存器的叶函数。

非素数归约先窄化至有符号 int16，再执行向下取整 Barrett 归约。
Q=3457 的移位为 26；Q=769 使用 24。
逆变换标志保留原始不归约、和归约及和/差归约阶段。
保留字面旋转因子表、最终耦合拆分、Karatsuba 表达式及递归 degree9 布局。
对角子乘积不替代完整多项式基乘；后续批量化仍待开展。

Prime 使用 Q=16776961、QINV=65793、有符号 low32 Montgomery 修正
和字面逆缩放常数 5548800。伪梅森折叠仍位于逆变换 len192。
方案模数 Q=2017 的提取及 `inverse.c` 保持不变。
未引入惰性阶段或环折叠改动。

PACK_PK 变体保留原始 Makefile 定义和作者 KAT 映射。
每个覆盖配置显式携带 `auxfunc.c` 和 `drng.c`，
因为覆盖配置替代默认配置，而非与默认配置合并。

延后驱动和收据位于工作区外：
`/Users/bytedance/Library/Caches/pqforge-arm-optimization/dtru/`.
运行任何驱动前，父任务必须显式发出 RELEASE TESTS。
验收仍要求全部 12 个配置的每个 API 达到 >=2.5x，
目标为 3.5x，并提供完整作者 KAT/证据归档。目前均未测量。
