# YuanYang.DSA 验证

[English](README-en.md)

三个参数模块均通过 14,208 次独立内核算术、别名和保护检查。
oracle 使用数学模运算和原始 Q1/Q2 表。

独立协议子进程比较每个公私钥和签名字节、长度、保护区、
返回码、DRNG 状态与消耗、消息边界、修改签名和无效长度。
保留原始 Q2 规范化行为。
每参数完整冻结 KAT 及全部六项内核 ABI 检查通过。

运行 `differential.py --kernel-library OPTIMIZED_MODULE
--reference-root BASELINE_MODULE_ROOT --optimized-root OPTIMIZED_MODULE_ROOT
--rounds 16`。生产模块导出六个 NTT 内核符号。

串行配对 10×3 测量覆盖 KeyGen、Sign、Verify 及其端到端总耗时。
原始构建、正确性、ABI 和性能证据保留在战役缓存 `round2-resume/sign-34/`。
