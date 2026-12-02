# NGCC 参考实现修订与验证

2026-12-02 已完成 118 个保留候选的公开讨论串收集，共 556 条消息。第一轮更新或适配 24 个候选，重建 131 个参数模块，全部通过 PQForge C API 正常流程。候选纳入范围仍为签名 33、KEM 41、密钥交换 9、哈希 35。本轮以参考实现的功能与兼容性为目标。

后续修复与最新结果见 [第二轮实现修复与验证](ngcc-remediation-stage2-20261202.md)：SQI Level1-eff 的两种编码均测得零新增存活分配，SHUTTLE 版本已补齐，9 项独立作者驱动比对及对应 KAT 通过，4 个 Phoenix-SM3 参数增加明确错误返回。以下保留第一轮记录，当前合并结果以 `metadata/ngcc/forum-review.json` 为准。

本文仅记录工程改动、来源版本和验证结果。逐项记录保留候选编号、消息链接及文件摘要。

## 已完成的改动

| 对象 | 本轮处理 | 已执行的验证 |
|---|---|---|
| DKEM | 接入作者的标量 NTT 层间归约及输入长度检查 | 12 个作者固定向量通过；3 个参数集共 36 项异常长度输入被拒绝；3 项作者 KAT 通过 |
| DARTS | 接入作者 Version 2.0 对应参考代码和更新向量 | 3 个参数正常流程及作者 KAT 全部通过 |
| Weaver | 接入作者更新的计数器传递与调用路径 | 3 个参数正常流程及作者 KAT 全部通过 |
| MasterCube | 接入论坛附件 V2.1 的填充处理及向量 | 3 个参数正常流程及作者 KAT 全部通过 |
| NEV-AKE | 接入作者更新的身份数据与测试向量 | 9 个参数正常流程及作者 KAT 全部通过 |
| SQIsign2D2 | 增加运行时有效性检查、失败返回、输入长度检查；修复部分临时内存释放和整数掩码操作 | 16 个模块正常流程与原始 KAT 全部通过；先成功验签后再提交修改消息/全零输入，全部被拒绝；128 项异常长度输入被拒绝 |
| ZC-DMC | 按作者公布的规则加入三位实例区分标记 | 6 个模块正常流程通过；固定输入的实例区分检查通过 |
| BiT | 适配新版共享代码目录与逐参数源文件列表 | 3 个参数正常流程通过 |
| Lore | 为更新的 SM3 实现补齐源文件及编译选择 | 8 个模块正常流程通过；新版源码覆盖 SM3 的 L1/L2，L3/L4 与 SHAKE 模块保留原有实现 |

同时覆盖 Aigis-Enc+、Aigis-Sig+、Chinith、CEDRUS+C、FLIT、HARE、Mithril、NEV、OAEP-NTRU、TRIKE、ZEN、GreatWall、Octarine、SHUTTLE、Sigurd。各模块的文件摘要与正常流程结果见 `metadata/ngcc/forum-review.json`。其中部分参数目录沿用原始源码，逐文件最终摘要保存在 `metadata/ngcc/forum-source-receipt.json`。

参考实现目录先从固定的社区作者目录快照更新，再对 DKEM、DARTS、Weaver 使用作者仓库固定提交补齐修订。MasterCube 与 NEV-AKE 使用作者论坛附件，附件摘要写入适配账本。修订只在独立源码目录中执行。

## 验证口径

正常流程通过的判据为：KEM 双方共享秘密一致；签名完成签名、验签并拒绝修改后的消息；密钥交换完成协议轮次且双方秘密一致；哈希重复输入一致且修改输入后输出变化。131 个模块均满足这一判据。

KAT 单独记录。DKEM、DARTS、Weaver、MasterCube、NEV-AKE 共 21 个参数通过作者新版 KAT，SQIsign2D2 的 16 个参数通过原始 KAT。其余修订还执行了代表参数的 KAT 检查；CEDRUS+C、Chinith、Sigurd、NEV 与旧向量的差异，在下载固定作者版本的向量后均通过复核。

按每个参数最新一次结果统计，本轮 KAT 为 49 项通过、3 项与旧版向量不匹配。历史差异和新向量复核记录同时保留。

Aigis-Enc+、Aigis-Sig+、SHUTTLE 的代表参数与旧版 KAT 仍有差异。本轮下载的固定作者发布材料未包含独立预生成向量，保留为待复核项。BiT、Lore、ZC-DMC 本轮以正常流程验证为主，尚未完成对应修订版本的独立 KAT 复核。

框架回归 15/15 通过。更新后的 ARM 模块包包含 117 个候选、579 个模块，全部可加载。CTL 沿用先前通过验证的 Linux x86 模块。

## 内存释放的实测范围

在 Linux x86 虚拟机内，使用同一个上游分配计数程序对 SQIsign2D2 Level1-eff 非压缩参考实现进行比较。每类调用先预热一次，再测量 4 次调用后的新增存活分配，数值为每次调用的平均值。

| 调用 | 修订前新增存活内存 | 修订后新增存活内存 |
|---|---:|---:|
| 密钥生成 | 234,212 B | 148,800 B |
| 签名 | 971,348 B | 621,896 B |
| 正常验签 | 473,426 B | 1,040 B |
| 非正常输入验签 | 473,426 B | 1,040 B |

已修复所处理的临时缓冲区释放路径。剩余内存增长仍需逐路径处理。上述数据来自增加输入长度检查之前的同一组内存释放补丁；最终长度检查版本完成了全部正常流程与 KAT 验证。

SQIsign2D2 的紧凑格式还有待作者修订的结构约束，本轮处理的是实现路径。其他尚未提供可下载代码的修订，以及需要进一步修改构造的讨论项，继续保留在后续工作范围。

## 复现与交付

固定基础版本：

- harness：`455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999`
- 作者目录快照：`47bd250d2268f5cad25d24b44dbd8a8c57463242`
- DKEM 作者版本：`5900418088dfa73b624dec1a2d4aaca751230b12`
- DARTS 作者版本：`bc1182b1a03063ee1abff191b1c545d9ec26e95e`
- Weaver 作者版本：`171138c01ca3f96db2d46d887c25604823bcb4c8`

主要工具：

1. `scan_ngcc_forum.py` 收集完整讨论串。
2. `adapt_ngcc_forum.py` 叠加作者目录快照，并执行本地修订。
3. `complete_ngcc_forum.py` 补齐共享目录、直接作者版本和附件更新。
4. `fetch_ngcc_author_vectors.py` 获取固定作者版本的预生成向量。
5. `refresh_ngcc_author_kats.py` 仅依据独立作者向量更新 KAT 摘要清单。
6. `test_ngcc.py` 执行正常流程/KAT；`test_ngcc_forum.py` 执行针对性回归。
7. `sqi_memory_regression.py` 记录 Linux 环境内的新增存活分配。
8. `report_ngcc_forum.py` 汇总来源、模块摘要及验证结果。

适配脚本需要全新的独立 harness 源码目录，按上面的固定版本执行。完成适配后再次运行 `patch_ngcc.py --functional`，再构建。完整复现需要相应作者目录、作者仓库和下载附件；这些输入及完整编译日志保存在外部缓存，仓库保留工具和轻量证据。

更新后的模块包：

`/Users/bytedance/Library/Caches/pqforge/ngcc-arm-forum-modules`

```sh
/tmp/pqforge-arm-release/pqforge ngcc list \
  /Users/bytedance/Library/Caches/pqforge/ngcc-arm-forum-modules
```

模块包中的 `modules.json` 记录二进制摘要；`forum-review.json` 记录本轮修订模块的正常流程结果。完整缓存与工作区文档均为本地交付。
