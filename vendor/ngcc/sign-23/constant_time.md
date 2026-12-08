# 常数时间审查：23 Shuttle

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementation codes and test vectors/Shuttle 算法实现源代码及测试向量/Implementations/Reference_Implementation/SHUTTLE-256/sign.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：签名密钥多项式/基、每次签名的掩码及采样器状态。公开数据：验证密钥、算法参数、消息和序列化签名。

- 分支/循环追踪：`Implementation codes and test vectors/Shuttle 算法实现源代码及测试向量/Implementations/Reference_Implementation/SHUTTLE-256/sign.c:302`；此 `if (!ok)` 分支位于密钥生成（`keygen_from_xi`），而非签名：`StretchS(1, s, e')` 的范数窗口检查（`:285-303`）失败时重新尝试。`s` 和 `e'` 是秘密，因此密钥生成尝试次数依赖秘密密钥材料，尽管 `:219-220` 的源码注释称其为公开数据分支。签名循环在 `:578-581`（`(z1, z2')` 的范数门控）和 `:599-610`（`pack_sig` 失败；Makefile 未定义 `SIG_RAW`）重启；这两处重启的秘密/公开依赖尚未确定。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。

体积优化构建的后续检查：`ntt_ref_fqmul`（`ntt_ref.c:50`）在包含秘密掩码 `y′` 的签名路径上计算 `a*b % NTT_Q`；与已审查的 `-O2` 构建不同，GCC `-Os` 生成硬件除法。计时信道及 EUF-CMA 伪造路径仍未展示，因此这是线索，而非已确认的攻破。
