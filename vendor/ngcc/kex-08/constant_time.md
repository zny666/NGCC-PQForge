# NIIKE 常数时间审查

[English](<constant_time-en.md>)

范围：NIIKE-lv128 代表性参考实现，并比较 lv256/lv512 密钥生成辅助函数。长期秘密为整数向量 `secretkey_t`；输出前的共享同源映射/j-不变量为秘密。公钥、对端编码及固定挠点/策略参数为公开值。

- `ngccapi/KEX_AlgorithmInstance.c:59-80,133-159` 应用秘密向量生成公钥或共享值。`protocols/bundleprotocols.c:47-59` 通过 `compare_gt` 和 `bundleswap_*` 掩码选择依赖秘密的同源方向，同时保持公开循环边界。第 60-70 行策略检查依赖固定遍历计数器，而非 `s[i]`。
- `NIIKE-lv128/protocols/bundleprotocols_internal.c:53-62` 拒绝超过公开边界的随机候选密钥向量项。这是可变的密钥生成工作；被拒绝候选并非返回密钥，因此未上升为保留秘密向量泄漏。lv512 辅助函数（`NIIKE-lv512/protocols/bundleprotocols_internal.c:53-79`）有逐字节相同的优化副本，以及独立的固定双密钥缺陷 `kex-08-2`。
- `protocols/bundleprotocols.c:193-213` 有仅调试模式启用的曲线相等断言/终止。检查是内部双分支计算的不变量，未证实为密钥恢复预言机。`ec/bundle_poly-mul.c:26-45,127-166` 中由长度驱动的多项式递归分支使用公开/固定多项式长度。

本次未确认新的常数时间报告。已以 `kex-08-1` 跟踪的原始共享密钥区分器是设计/输出分布问题，而非计时泄漏。lv512 固定双密钥循环独立跟踪为 `kex-08-2`，是直接密钥生成缺陷而非计时泄漏。本审查未完整分析机器码或恶意对端密钥。
