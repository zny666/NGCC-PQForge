# 常数时间审计：hash-02

[English](constant_time-en.md)

范围：已归档的参考实现，固定摘要参数和固定消息长度。消息内容与中间状态视为秘密；依赖长度的分组数量已记录，但不作为候选特有漏洞。本轮不包含其他优化实现及微架构测量。

参考入口：`AXIS/Implementations/Reference_Implementation/AXIS-1024/CryptHash_AlgorithmInstance.c:6`。

`axis_core_hash_bits` 选择独立的非字节对齐路径（`axis_core.c:1698-1704`）。其非线性更新调用 `axis_flip_bit`，条件依赖状态/消息比特（`axis_core.c:160,633-638`）；GCC `-O2` 在通用路径中保留条件跳转。字节对齐的快速路径采用比特切片（`axis_core.c:1592-1596`）。问题：hash-02-2。

2026-11-17 使用参考 AXIS-512 和提交包的编译标志进行测量：对于 501 位消息，指令数随消息变化，全零消息比随机消息快约 12,900 个周期。该路径中的 `axis_write_digest_bit`（`axis_core.c:1152-1158`）也根据每个摘要比特分支。504 位对照未显示这种依赖。由于已测得泄漏信道，hash-02-2 评级为中等。

优化目录的字节对齐路径在不使用 BMI2 时，以消息字节索引含 256 项的打包表（`axis_pack_message64_reverse_block`），包括 Makefile 的可移植目标和 AVX2 目标。问题：hash-02-5（低；未测得计时差异）。

状态：已实测的问题（hash-02-2）和源码确认的问题（hash-02-5）。参见所引源码行；仅凭这一结果不能推断完整的密钥恢复或伪造攻击。
