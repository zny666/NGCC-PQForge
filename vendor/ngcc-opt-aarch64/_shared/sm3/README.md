# 共享 AArch64 SM3 覆盖层

[English](README-en.md)

负责的候选：COMPASS（`kem-11`，四个参数）、Rudraksh2（`kem-34`，
三个参数）、PolarKEM（`kem-29`，三个参数）。

每个候选编译 `asm/sm3.S`，由它包含 `kernel.inc` 和 `ring.inc` 中实际的共享汇编。
不存在 C 转发内核。四路内核在十六个向量寄存器组成的环中扩展全部 68 个
SM3 调度字，并以独立的 32 位 lane 执行全部 64 轮。
各轮展开并轮换寄存器角色。SHA3 `eor3` 减少三输入 XOR 操作；未使用 SM3 硬件指令。
标量汇编内核处理单流哈希、公共前缀和单元素批次。
两个内核均保留所使用的 AArch64 被调用者保存寄存器。

`aux_helpers.inc` 保留 ICCS 声明和原始 HMAC/pseudohash 逻辑。
仅机械替换压缩函数体和 pseudoXOF 函数体。
`drng_helpers.inc` 同样保留原始派生和状态更新，替换其压缩函数和本地哈希生成循环。
55 字节 DRNG 序列仍为 `V, V+1, ...`，包含大端进位和回绕。
未使用的 SIMD lane 不消耗随机数，也不更新 DRNG 状态。

XOF 对完整前缀块只哈希一次，随后批量处理独立的大端 32 位计数器。
它保留全部七种部分字节输入偏移、填充边界、输出规范化、输入输出重叠、
分配大小、分配失败返回码和无效摘要长度诊断。
它还保留 ICCS 现有的双字长度编码表达式，使超大消息下的行为保持原样。
分配失败诊断保留原文本，文件和行号位置指向覆盖层。

使用通用构建器构建各候选，保持参考源码不变：

```sh
python3 tools/arm_optimization.py build --id kem-11 \
  --work /Users/bytedance/Library/Caches/pqforge-arm-optimization/sm3/work11 \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/sm3/out --jobs 14
```

对 `kem-34` 和 `kem-29` 重复操作，分别使用 `work34` 和 `work29`。
运行差分检查和含 100 条记录的基线 KAT 检查：

```sh
python3 -B vendor/ngcc-opt-aarch64/_shared/sm3/test_sm3.py --kat
```

测试验证输出、防止输出越界、检查完整 DRNG 状态、覆盖任意独立 SIMD 状态，
并跨越 255 和 65535 的计数器边界。生成的证明和 KAT 文件保留在缓存中。
默认测试缓存为 `sm3/out`，与上述构建输出一致。
`test_native.c` 增加 ASan/UBSan 覆盖，并通过 `-DPQF_SM3_TRACE` 提供可选汇编入口计数器。
生产构建不定义此宏。`test_alloc.c` 注入第一次和第二次分配失败，检查输出保持不变。

性能验收由父任务的配对运行器负责。正确性通过和汇编执行尚不足以满足 2.5x 端到端验收。
使用 `tools/benchmark_arm_optimization.py` 和三份构建收据采集完整作者 KAT、
交替配对、逐操作计时及完整 KEM 总耗时。`--qualify` 留待协调后的安静运行。
