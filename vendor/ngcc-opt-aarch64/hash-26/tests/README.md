# CHIME 验证

[English](README-en.md)

此内核采用保留的 fused20 候选：寄存器路由、XAR/EOR3 和 BCAX 替代通用 AdvSIMD 轮序列。
清单声明 AdvSIMD 和 FEAT_SHA3。包装与公开 API 行为保持不变，包括忽略摘要选择器。
每个已定义的部分轮数出口均写出完整 192 字节状态。
非正轮数在访问状态前返回。

`model.py` 是冻结 C 置换的独立整数行/字转写，包含其 32 位重排和交替分支旋转。
`validate.py` 在全部 0–20 轮和 16 种对齐下检查全零/全一状态、
32 个固定种子随机状态及全部 1536 个单比特状态。
每个生产模块通过 527,520 次全状态比较、774 次 ABI 探测和 96 个精确保护页放置。
已定义轮数范围止于 20；更大轮数下冻结 C 会读超轮常量表。

使用仓库外新路径的示例：

```bash
python3 tools/arm_optimization.py build --id hash-26 \
  --work "$CACHE/work" --output "$CACHE/build" --jobs 14
clang -dynamiclib -O2 -fPIC "$ABI_SOURCE" -o "$CACHE/abi.so"
python3 vendor/ngcc-opt-aarch64/hash-26/tests/validate.py \
  --build "$CACHE/build" --abi "$CACHE/abi.so" --output "$CACHE/validation"
python3 vendor/ngcc-opt-aarch64/hash-26/test_assembly.py --released \
  --baseline "$BASELINE" --optimized "$CACHE/build/modules" \
  --abi-library "$CACHE/abi.so" --output "$CACHE/differential"
python3 "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-26.build.json" \
  --output "$CACHE/full-kat"
```

ABI 源码为战役的四参数 `abi-reused.S`。
完整冻结 KAT 是额外发布门禁，覆盖两个参数的每族向量。
父任务还通过对照独立链接的冻结 C 和保留的已发布前驱的三方原生模型比较：
每参数 1,602,552 次状态/API/重叠检查，包含部分位填充、容量前馈、
直接公开入口、忽略选择器和空消息行为。
保护页检查在隔离子进程中运行，包含只读消息页和非对齐空余区哨兵。

历史探索测量作为前序证据保留。
采用源码在新配对计时前重新构建并验证。
源码清单、原生原始库、前驱固定记录、全部 oracle/KAT/页收据和原始样本
保留在仓库外战役缓存的 `round2-resume/hash-26` 下。

两次独占配对运行使用 30 样本 × 3 批次、56 字节消息及每样本 512 次调用，
归一化到单次调用。相对冻结参考，CHIME-512 测得 2.280/2.281×，
CHIME-1024 测得 2.242/2.230×。相对前驱直接配对收益为 1.270/1.295×。
在 4096 字节、每样本 32 次调用下，相对参考为 2.232/2.242×，
相对前驱收益为 1.316/1.306×。两个短消息比值仍低于 2.5× 目标。
唯一发布表采用短消息确认数据。
