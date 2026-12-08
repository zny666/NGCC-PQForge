# 常数时间审查：22 Rhyme

[English](constant_time-en.md)

范围：参考实现，仅检查代表性实例 `Implementations and Test_Vectors/Implementations/Reference_Implementation/Rhyme-SM3/Rhyme-SM3-128/src/sign.c`。其他实例和优化实现尚未证明源码等价。这是源码层面的初查，并非常数时间认证。

秘密数据：签名密钥多项式/基、每次签名的掩码及采样器状态。公开数据：验证密钥、算法参数、消息和序列化签名。

- 分支/循环追踪：`Implementations and Test_Vectors/Implementations/Reference_Implementation/Rhyme-SM3/Rhyme-SM3-128/src/sign.c:352`；循环 `while (t >= p) t -= p` 对涉及私有签名基和秘密高斯掩码的 NTT 乘积和执行 0–6 次迭代。
- 查表与除法/取余：此次源码初查不能证明这些操作不存在，也不能证明编译结果为常数时间。这里只对上述明确追踪的操作数分类。公开长度、固定参数和验证器检查不列为问题。

评估：此次代表性源码初查未形成新的漏洞报告。要确认常数时间行为或可利用的泄漏，仍需针对具体编译器和架构开展计时及缓存测试。

复用此结果前，请重新检查引用的源码行及其调用者。计时结论需要受控测试：保持公开输入相同，改变秘密状态，并设置公开值对照组。

除法的后续检查：`src/sign.c:152-159` 计算 `a->coeffs[i] % zpntt_prime()`；`:300-308` 的调用在每次签名时处理长期短基和 `s_tail`。在 Rhyme-SM3-128 参考构建中，GCC `-O2` 在 `sign.o` 中生成四条 `idiv` 指令。虽然素数公开，这些除法的操作数是秘密。密钥派生工作在不同消息间固定，因此仅凭源码追踪与指令计数，不能证明选择消息预言机、可恢复的系数信息或伪造。这是高优先级测量/密码分析线索，并非已证明的 EUF-CMA 攻破。

从仓库根目录复查：设置 `ref='sign-22/Implementations and Test_Vectors/Implementations/Reference_Implementation/Rhyme-SM3/Rhyme-SM3-128'`，然后运行 `cc -O2 -std=gnu11 -w -fwrapv -DRHYME_NO_AES -DRHYME_MODE=128 -DOUTPUT_BLANK_TEST_VECTORS=0 '-DALGORITHM_INSTANCE="Rhyme-SM3-128"' -I"$ref" -I"$ref/include" -I"$ref/src" -I"$ref/src/keygen" -Iapi -S "$ref/src/sign.c" -o - | rg -c '\bidiv'`；该构建输出 `4`。

体积优化构建线索：GCC `-Os` 还在计算签名中间值时到达的 `freeze`、`creduce` 和 `freeze2q`（`src/reduce.h:20-35`）中生成除法。形成报告前，应区分秘密派生调用与仅处理公开值的约减。

查表的后续检查：`src/sampler.c:343-357` 对表中每个候选偏移 `V[t]` 读取 `exp_lut[abs(y1[i])]`，随后读取 `exp_lut[abs(y1[i]+V[t])]`；该表含数百个表项。`y1` 是秘密的一次性签名掩码，而已接受签名公开 `z1`，不公开 `y1`。`:352-366` 对 `V` 的扫描在接受的偏移处结束，因此其迭代次数就是 `v = z1[i]-y1[i]` 在公开表 `V` 中的索引；`src/sign.c:386-394` 随后计算 `z_bottom = y_bottom + s_tail*v`。采样 `y1` 的 `cdt_sample`（`:126-144`）在依赖采样值的地址读取 `cdt[mid]`，且仅在幅值非零时取符号字节。因此细粒度查表轨迹可能泄露无法从签名模拟的信息；观测粒度是否足以恢复掩码并伪造，仍待研究。这比仅观察每密钥固定的 `idiv` 计时是更强的密码分析线索。
