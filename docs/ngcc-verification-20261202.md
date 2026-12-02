NGCC 参考接入验证记录（2026-12-02）
=================================

本轮目标已达到逐候选完整流程覆盖：118 个纳入候选全部至少有一组参数通过 PQForge C API；各参数的结果继续分别保留。范围为 KEM 41、签名 33、密钥交换 9、哈希 35。Tins/sign-29 的撤回记录保留在候选清单，未构建。

| 验证项 | 已完成结果 |
|---|---|
| ARM 原生完整流程 | 117 个候选至少一参数通过 |
| Linux x86 CTL | 257-512、769-1024、3329-2048 三参数均通过 |
| ARM 框架回归 | 15/15，包括原有 Provider/API/KAT 与新增上下文测试 |
| Linux x86 框架回归 | 5/5；128 级标量配置 |
| Linux x86 新增上下文测试 | 使用真实 CTL 模块，四线程隔离、随机源失败、缓冲区与句柄生命周期通过 |
| ARM 模块包 | 579 模块、117 候选；逐文件 SHA-256 核对通过 |
| ARM 安装后加载 | 579/579 模块可加载，Aigis KEM 完整流程通过 |
| x86 初始模块包 | CTL 与 CS，共 6 模块；安装目录命令成功加载 |
| 结果汇总工具 | 双架构记录及异常退出保留测试通过 |

固定源码提交为 `455fed5b6879ad7d5e2dbc4af68b73dc0ca5d999`。本轮采用参考实现及常规 `-O2`，新增代码负责四类接口、动态模块加载、随机状态隔离、命令行及批量构建/测试。通用参考调用在全局锁内执行，以保护上游可变全局数据。新候选通过 `pqf_ngcc_*` 接口使用；OpenSSL Provider 当前注册 Scloud+/Frost。

**参数与 KAT 的剩余工作**

全参数 ARM 正常流程、ARM 官方 KAT 和 x86 批量构建已启动，收集时仍有计算任务运行。`metadata/ngcc/verification.json` 和 `.tsv` 是收集时的结果快照。某候选已有一个 PASS 时，其余失败或未完成参数仍单独记录。官方 KAT 的 PASS、MISMATCH、CRYPTOFAIL 分别保留；KAT 缺项继续等待计算完成与复核。x86 当前只对 CTL/CS 做了单独集成验证，其他候选的 x86 验证随批量构建继续补齐。

Phoenix-SM3 384/512 参数的参考代码从 32 字节 SM3 摘要复制 48/64 字节，正常签名验签失败。SQIsign2D² 八个非压缩参数接受修改消息。UVW 的验签接口返回值已修正，128 参数通过，其余参数结果继续收集。MORNING-ATLAS 已修复独立签名长度和越界消息复制，四参数正常流程通过；其修正结果会与错误长度生成的旧 KAT 文本存在差异。上述失败状态及修复范围均保留，没有通过改变密码构造来覆盖异常。

**本机交付位置**

- 工程：`/Users/bytedance/dev/PQForge`
- ARM 构建：`/tmp/pqforge-arm-release`
- ARM 安装：`/tmp/pqforge-ngcc-install`
- ARM 模块：`/Users/bytedance/Library/Caches/pqforge/ngcc-arm-modules`
- x86 构建与安装（Colima VM 内）：`/tmp/pqforge-ngcc-build`、`/tmp/pqforge-ngcc-x86-install`
- x86 模块：`/Users/bytedance/Library/Caches/pqforge/ngcc-x86-modules`
- 原始构建/测试记录：`/Users/bytedance/Library/Caches/pqforge/ngcc-*`

使用与复现步骤见 [接入说明](ngcc.md)。候选来源与检查日期见 `metadata/ngcc/candidates.json`；`metadata/ngcc/evidence.json` 保存构建/修复记录和原始日志在收集时的 SHA-256。
