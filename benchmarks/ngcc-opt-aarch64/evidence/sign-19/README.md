# Phoenix（sign-19）端到端优化证据

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| Phoenix-SHAKE-128f | 0.64x | 9 |
| Phoenix-SHAKE-128s | 0.73x | 9 |
| Phoenix-SHAKE-192f | 0.80x | 9 |
| Phoenix-SHAKE-192s | 0.73x | 9 |
| Phoenix-SHAKE-256f | 0.77x | 9 |
| Phoenix-SHAKE-256s | 0.69x | 9 |
| Phoenix-SHAKE-384f | 0.69x | 9 |
| Phoenix-SHAKE-384s | 0.65x | 9 |
| Phoenix-SHAKE-512f | 0.57x | 9 |
| Phoenix-SHAKE-512s | 0.62x | 9 |
| Phoenix-SM3-128f | 0.49x | 9 |
| Phoenix-SM3-128s | 0.50x | 9 |
| Phoenix-SM3-192f | 0.53x | 9 |
| Phoenix-SM3-192s | 0.37x | 9 |
| Phoenix-SM3-256f | 0.44x | 9 |
| Phoenix-SM3-256s | 0.44x | 9 |

下文采纳评估的基线为任务开始时已采用的 AArch64 优化实现，先冻结、构建，再修改候选；上表则相对无优化参考基线。正式范围是 SHAKE-128/192/256/384/512 的 f/s 与 SM3-128/192/256 的 f/s，共 16 项。目标是每项 `keygen + sign + verify` 的端到端 WALL 均值和中位数均达到基线的 1.5 倍加速。

## 实现

- [batch.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/batch.c) 在候选内部组织独立哈希。SHAKE 使用两个 64-bit SIMD lane；16/24/32 字节节点支持一、两节点直接吸收，48 字节支持单节点直接吸收，较长输入走双路多 rate-block 路径。
- [keccak.S](../../../../vendor/ngcc-opt-aarch64/sign-19/asm/keccak.S) 的短双路入口直接读取 seed、两个地址和输入，避免拼装输入与完整状态回写；RAX1 生成列差分，XAR 合并 theta/rho，BCAX 实现 chi。保留既有标量入口及 AAPCS64 的 d8-d15。
- SM3 的独立压缩状态使用本地四路 NEON 路径，保留大端状态、原始 32-byte 地址、padding 和长度计数。六项正式 SM3 参数复用既有 [sm3_drng.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/Phoenix-SM3-128f/sm3_drng.c) 标量汇编压缩桥接；共享内核保持只读。
- [gwotsx1.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/gwotsx1.c) 将相同 radix 的独立链分组推进，在原始 hash step 之前捕获签名，保持链顺序、地址和最终公钥哈希。
- [octopus.c](../../../../vendor/ngcc-opt-aarch64/sign-19/glue/octopus.c) 批量生成四个独立叶节点，并以各高度递增 cursor 替代每节点全量扫描认证条目。签名槽位、父节点顺序和 tree 地址保持原样。
- [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-19/implementation.json) 仅为正式 16 项接入上述本地文件。SHAKE-384s/512f/s 获得批处理内核；标量 hash/thash 仍按各自 recipe 选择。配置要求 `FEAT_SHA3`。

首轮通用 pair 拼装在 SHAKE-128f 单样本下为 0.846x。短双路入口和 round 调整后为 1.327x，再加入 GWOTS 批处理后为 1.911x；SM3 四路路径进一步改善 SM3 参数。这些探索记录用于选择实现，正式结论仅使用冻结后的 3×3 记录。

## 测量与验证

Apple M4 Pro/macOS，冻结 runner，56-byte 消息，每项双方各 3 批 × 3 样本，共 9 对；批次间交替基线与优化侧的执行顺序。每个运行进程单线程，构建、定点差分和测量统一通过 `python3 tools/quiet_command.py --cores 4 --duty 1 -- ...` 串行执行，pair 显式绑定双方 build report。

每个样本的端到端 WALL 为三个操作耗时之和。mean 加速比为双方该总耗时的均值之比，median 加速比为双方该总耗时的中位数之比。达标口径为端到端总耗时，单独操作不要求均达到 1.5x。

正式重建之前，整组 114 个输入 closure 文件已快照冻结，包含未激活源码和实际引用的共享依赖；4 个新增源码均已接入，无未采纳新增 trial 源码。重建后源码与 `implementation.json` 保持不变。

定点逐字节差分覆盖：随机 Keccak 标量/双路状态、全部 7 个短双路入口及原地读写；全 16 项的 PRF/thash 双节点原地批处理、GWOTS 签名/非签名及地址、Octopus root/认证路径/地址。pair 内置检查双方 public output。按任务要求，验证范围限定为这些必要定点差分与内置输出检查。

## 缓存与审计

缓存根目录：`<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/phoenix/`。

- `source-freeze.json`、`final-source-snapshot/`：整组输入与快照。
- `baseline-build/sign-19.build.json`、`final-build/sign-19.build.json`：显式构建记录与模块 SHA-256。
- `final-diff.json`、`final-short-diff.json`：必要定点差分结果。
- `final-<parameter>/receipt.json`：每项 6 份 raw batch 记录、指纹和均值/中位数。
- [parent-confirmation.json](file://<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/phoenix/parent-confirmation.json)：全 16 项 receipt 索引、复算结果、完整 source closure 与模块哈希。

审计从 raw records 复算，检查完整输入集合及字节哈希、双方模块/构建/runner 指纹、public output、批次数与样本数。

## 受限配置

另外 8 项为 SM3-384f/s、SM3-512f/s，以及四项对应的 `-PQForge-Wide-v1` 配置。它们没有冻结的已测 baseline，保持原 recipe 与既有受限状态，单列于父确认文件；本轮未构建、未测量，不纳入性能覆盖或达标结论。

## 参考来源

[SPHINCS+ AArch64 f1600x2](https://github.com/sphincs/sphincsplus/blob/master/shake-a64/f1600x2.s) 与 [接口说明](https://github.com/sphincs/sphincsplus/blob/master/shake-a64/f1600x2.h) 提供双路 Keccak 与 SHA3 指令组织的第一手参考；本轮短吸收入口和链调度在 Phoenix 候选内实现。SM3 编码、域分离与 Octopus/GWOTS 语义以只读 `vendor/ngcc/sign-19` 提交源码为准，并直接对冻结优化基线做精确差分。

## 正式结果

全 16 项通过双方各 9 样本的 3×3 正式测量及 raw/完整 closure 审计。mean 为 1.8590–2.6830x，median 为 1.7400–2.8192x；均满足逐参数 1.5x 门槛。每行对应缓存 `final-<parameter>/receipt.json`。

| 参数 | E2E WALL mean 加速比 | E2E WALL median 加速比 |
| --- | ---: | ---: |
| Phoenix-SHAKE-128f | 2.2633x | 2.3056x |
| Phoenix-SHAKE-128s | 2.6076x | 2.4999x |
| Phoenix-SHAKE-192f | 2.3024x | 2.2979x |
| Phoenix-SHAKE-192s | 2.3921x | 2.3422x |
| Phoenix-SHAKE-256f | 2.6830x | 2.4121x |
| Phoenix-SHAKE-256s | 2.2936x | 2.2102x |
| Phoenix-SHAKE-384f | 2.2916x | 2.3957x |
| Phoenix-SHAKE-384s | 2.6142x | 2.7213x |
| Phoenix-SHAKE-512f | 2.5935x | 2.8192x |
| Phoenix-SHAKE-512s | 2.5439x | 2.4882x |
| Phoenix-SM3-128f | 1.8590x | 1.7400x |
| Phoenix-SM3-128s | 2.2140x | 2.1819x |
| Phoenix-SM3-192f | 2.1210x | 2.1447x |
| Phoenix-SM3-192s | 2.3461x | 2.1077x |
| Phoenix-SM3-256f | 2.1217x | 2.1326x |
| Phoenix-SM3-256s | 2.6080x | 2.1175x |
