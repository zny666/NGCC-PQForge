# 常数时间审查：15 MORNING-ATLAS

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementation/Reference_Implementation/lwrdsa192/SIG_lwrdsa192.c`。`SIG_lwrdsa128.c`、`SIG_lwrdsa192.c` 和 `SIG_lwrdsa256.c` 在参考目录内及优化目录内分别逐字节相同；两种目录彼此不同，`lwrdsa512` 文件及分参数 `poly.c` 文件也不同。这是源码层面的初查，并非常数时间认证。

秘密数据：签名密钥多项式/基、每次签名的掩码及采样器状态。公开数据：验证密钥、算法参数、消息和序列化签名。

- 分支/循环追踪：`Implementation/Reference_Implementation/lwrdsa192/SIG_lwrdsa192.c:365`；`polyvecl_chknorm(&z, …)` 拒绝依赖私钥的响应时签名器重试。第 399–402 行在首个不匹配系数处用 `goto rej` 退出 `w1` 比较循环。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。
