# MEGASCON 验证

[English](README-en.md)

SHA3 内核在 1–16 轮使用仅查表常量路径，超过 16 轮保留 SplitMix64 路径。
批量吸收在 rate 为 128 和 160 的普通海绵/XOF 块之间将全部 256 字节状态保留在寄存器中，
每块 15 轮。奇数轮块交替使用寄存器组。
F-sponge 保留容量区前馈，并使用精确宽度 XOR 载入。

MIX 使用 XAR 合并旋转 XOR 对：
`R_d(u) XOR R_b(v) = R_d(u XOR R_(b-d)(v))`.
这使每个双向量行从 14 条指令减至 12 条，旋转常量和全状态置换保持不变。
所需特性仍为 AdvSIMD 和 FEAT_SHA3。

`model.py` 独立于汇编表达原始 64 位行置换。
`bulk.py` 在 0/1/2/3/14/15/16/17/18/31/32/63/64/65 轮及全部 16 种对齐下
比较三个全状态入口。它另行建模两个 rate、计数 0/1/2/3/4/5/8/17 的批量吸收，
包含寄存器组奇偶切换。十个生产模块各通过 704 次数学比较、
705 次 ABI 探测和 116 个保护页放置。
零块空指针调用在不访问状态或源的情况下返回。

使用仓库外新输出路径的示例：

```bash
python3 tools/arm_optimization.py build --id hash-18 \
  --work "$CACHE/work" --output "$CACHE/build" --jobs 14
clang -dynamiclib -O2 -fPIC "$ABI_SOURCE" -o "$CACHE/abi.so"
python3 vendor/ngcc-opt-aarch64/hash-18/tests/bulk.py \
  --build "$CACHE/build" --abi "$CACHE/abi.so" --output "$CACHE/bulk"
python3 vendor/ngcc-opt-aarch64/hash-18/test_assembly.py \
  --baseline "$BASELINE" --optimized "$CACHE/build/modules" \
  --output "$CACHE/differential.json"
python3 "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-18.build.json" \
  --output "$CACHE/full-kat"
```

ABI 源码为战役的八参数 `round2-resume/abi8.S`。
保留的公开驱动对照不可变参考模块检查部分位填充、XOF 输出和别名。
父任务还通过独立哈希/填充/前馈/XOF oracle、无效和小数输出长度、
负/零 XOF 输出、完全/部分重叠、源不可变性、公开 API 读写页边界，
以及全部十个参数的每族冻结 KAT。

两个候选及其源码/构建/测试/原始计时证据保留在仓库外战役缓存的 `round2-resume/hash-18`。
第一个候选源码保留在 `candidate01/source`；融合 MIX 候选使用 `build-parent-02`。

两次独占配对 56 字节运行使用 30 样本 × 3 批次，每样本 256 次调用，归一化到单次调用。
相对参考初次为 3.749–4.130×，确认时为 3.835–4.095×。
相对前驱的直接配对收益为 1.073–1.112×。
在 4096 字节、每样本 32 次调用下，相对参考为 4.132–4.396×，
相对前驱为 1.099–1.138×。
唯一发布表采用短消息确认数据。早期仅查表/吸收候选的短消息收益较小，
作为证据保留，未用于发布。
