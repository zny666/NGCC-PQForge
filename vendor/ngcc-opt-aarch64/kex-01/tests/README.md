# ADKEX AArch64 汇编

[English](README-en.md)

范围：仅 kex-01，ADKEX-128/256/512。未编辑共享或参考源码，未提交或推送。
要求 AdvSIMD 和 FEAT_SHA3（EOR3）；不使用 SM3 或 SVE 指令。
算术使用自然顺序和精确有符号中间量。

## 冻结候选

缓存根目录：`/Users/bytedance/Library/Caches/pqforge-arm-optimization/adkex`

- 模块：`v12/modules/kex-01/lib/libADKEX-{128,256,512}.so`
- 构建收据和选项：`v12/kex-01.build.json`
- 精确编译输入快照：收据的 `source_snapshot` 目录。
- 构建日志：`v12/kex-01.build.log`
- 差分证据：`v12/differential.json`，239,910 次比较通过。
- 直接原语：`v12/primitives.json`，15,640 次比较通过。
- ADKEX-128 10,000 样本协议比较：`stress-v12-128/result.json`，
  两个运行器退出码均为零，确定性公开校验和一致。
- 完整 KAT、生成输出、配对原始测量和摘要：
  `exploratory-v12/kex-01/ADKEX-{128,256,512}/`.

| 参数 | 基线中位数 ns | 汇编中位数 ns | 探索加速比 |
|---|---:|---:|---:|
| ADKEX-128 | 212562.5 | 76042.0 | 2.7953x |
| ADKEX-256 | 570312.0 | 192042.0 | 2.9697x |
| ADKEX-512 | 1837062.5 | 365416.5 | 5.0273x |

这些测量使用基线/汇编交替批次，每批 30 样本、三个批次、一个工作进程，消息大小为 56。
端到端指既有 `complete_protocol` 操作，不是相互重叠 API 操作之和。
三个参数的完整 KAT 均通过，配对公开输出校验和一致。
在父任务协调空闲串行验收运行前，全部测量仍为探索结果。
ADKEX-128/256 尚未达到 3.5x 目标。

## 实现

`asm/arithmetic.S` 实现正逆 NTT、精确 Barrett 归约、Montgomery 乘法、
基乘、加减和转换。最后两个前向阶段和最初两个逆向阶段使用 NEON 结构载入
批量执行多个独立蝶形。有界常量 Montgomery 乘积使用 SQDMULH 和 SHSUB；
任意多项式乘积保留全宽 SMULL。

`asm/sm3.S` 实现单流整数和四/八流 NEON SM3。
八流函数保留 d8-d15，并在使用轮之前即时扩展调度字。
标量调度展开，常量预旋转。本地胶水保留参考填充、位串语义、
DRNG 状态转换和拒绝采样块边界。
矩阵和固定噪声哈希输入直接构造独立计数器 lane。

## 检查

`differential.py` 覆盖算术、原地加减、矩阵转置、噪声、
填充边界附近全部部分位偏移、XOF 长度和 DRNG 状态/输出。
`primitives.py` 额外覆盖 tomont 的全部 65,536 个 int16 输入、
随机全 int16 NTT 和跨一至五块的无关八 lane SM3 状态。
`stress_protocol.py` 归档两个运行器调用、模块摘要、原始记录、
日志和精确确定性公开比较；从不进行计时验收。
`microbench.py` 和 `profile.py` 属于探索工具。

早期画像失败保留在 `profile-v1b`；
后续 10,000 样本基线和 v6 ADKEX-128 画像调用通过。
这尚未确定早期失败的原因。

不得修改冻结模块或收据。源码更改后在新缓存目录重建，随后运行完整 KAT 和配对检查。
保留失败尝试、早期构建目录、日志、原始文件和精确源码快照。
父任务安静窗口期间不应启动额外 CPU 工作负载。
