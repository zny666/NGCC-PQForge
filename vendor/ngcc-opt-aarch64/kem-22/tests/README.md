# Mithril 验证

[English](README-en.md)

三个生产模块均通过 32 次迭代的独立叶函数/多项式/环/PKE/KEM 差分测试、
完整冻结 KAT 和 AAPCS64 被调用者保存检查。
协议比较包含全部返回字节、长度、篡改密文、无效私钥长度及最终 DRNG 状态。
保留参考解码器行为。

32×32 NEON 叶函数计算模 2^16 普通卷积。
参考 Toom 插值和环折叠保留原始中间宽度及有符号移位。
七个内部输出数组各容纳 64 个系数；插值使用原始 63 个系数。

运行 `differential.py --reference-dir BASELINE_LIB_DIRECTORY
--optimized-dir OPTIMIZED_LIB_DIRECTORY --iterations 32`。
维度取自模块公开大小查询函数；Mithril-256 使用 LOGT=4。

正式性能采用串行配对 10×3 API 测量。
结果位于 `benchmarks/ngcc-opt-aarch64/comparison.csv`；
构建、差分和计时证据位于战役缓存 `round2-resume/kem-22/`。

两次运行测得端到端 2.749644–2.762951×（128）、
3.074755–3.081945×（256）和 3.464163–3.620456×（512）。
表格采用最终运行。最大参数在该次运行超过 3.5×；其两次运行范围跨越此门槛。
