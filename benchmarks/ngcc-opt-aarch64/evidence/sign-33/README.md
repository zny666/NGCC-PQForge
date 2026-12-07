# VDOO（sign-33）优化说明

[English](README-en.md) · [最终 CSV](../../comparison.csv) · [源码配置](../../../../vendor/ngcc-opt-aarch64/sign-33/implementation.json)

vdoo_256 与 vdoo_512 的密钥生成按 256 个系数分块，复用有限域查表。新增四输出、32 字节分块的汇编归约，一次源数据加载和高低半字节拆分服务四个输出，EOR3 合并查表乘积与累加值；三角及矩形矩阵操作、矩阵转置乘法和 S 变换使用该内核，不满四输出或 32 字节的部分回退到单输出内核。生成 S/T 及其逆矩阵时，四个标量三角矩阵求逆/乘法改为连续行向量更新，复用原有限域查表汇编，最终只转存一次列优先输出。保留逐字节随机数调用顺序。GF(16) 参数沿用原有生成路径。

| 参数 | 端到端均值提升 | 中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| vdoo_256 | 1.606× | 1.555× | 15 |
| vdoo_512 | 1.431× | 1.392× | 15 |

提升倍数相对任务开始时冻结的 AArch64 采用实现。每侧交替顺序配对测量，消息长度 56 字节，API 单线程，Apple M4 Pro/macOS。端到端为同一样本三项 API 操作耗时之和。CSV 使用 µs，cycle 按 4.5 GHz 估算。

原生内核对照通过 1536 个边界及随机用例；完整 API 字节与状态对照通过 24 个用例，包括输出长度、返回值、随机数状态和修改密文/签名。两个参数的完整参数 KAT 均通过。

原始样本、模块、源码快照、构建选项和验证记录保存在工作区外缓存 `/Users/bytedance/Library/Caches/pqforge-arm-optimization/hep-vdoo-bike-deeper/`：`confirmation/sign-33/<参数>/receipt.json`、`optimized/sign-33/sign-33.build.json`、`oracle.json`、`api-diff.json`、`kat.json`。仓库仅保留采用源码、最终 CSV 与双语说明。

S 变换查表按四输出内核的交错顺序直接缓存，跨分块复用，减少每块的表重打包。

四输出汇编另通过 66 个保护页边界用例，输入、输出和表的末端均紧邻不可访问页；见缓存 `guard-vdoo.json`。

四个三角矩阵内核另通过 112 个 ASan/UBSan 标量参考对照，覆盖 1/15/16/17/31/32/33/63/64/65 与实际矩阵尺寸，以及零对角元素。见缓存 `validate-triangular.json`。
