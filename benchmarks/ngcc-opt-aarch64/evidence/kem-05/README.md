# BIKE-MLThre（kem-05）优化说明

[English](README-en.md) · [最终 CSV](../../comparison.csv) · [源码配置](../../../../vendor/ngcc-opt-aarch64/kem-05/implementation.json)

BIKE_v2_256 与 BIKE_v2_512 的稀疏乘法使用连续区间字级循环移位。扩展 Euclid 求逆追踪两条系数多项式的次数上界，只更新有效字区间；达到环边界时使用循环移位回退，避免每一步扫描整个环。解码按每个循环偏移拆成两个连续区间，用 NEON 累加全部位置的计数；计数为 uint16，覆盖 512 参数 DV=273。每轮阈值统计与主翻转判断复用同一份计数，掩码翻转跳过未选中的位置。syndrome 更新时机、模型输入、阈值策略与迭代顺序保持原样。128 参数沿用原有源码路径。

| 参数 | 端到端均值提升 | 中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| BIKE_v2_256 | 1.148× | 1.168× | 15 |
| BIKE_v2_512 | 1.299× | 1.260× | 15 |

提升倍数相对任务开始时冻结的 AArch64 采用实现。每侧交替顺序配对测量，消息长度 56 字节，API 单线程，Apple M4 Pro/macOS。端到端为同一样本三项 API 操作耗时之和。CSV 使用 µs，cycle 按 4.5 GHz 估算。

原生内核对照通过 58 个边界及随机用例；完整 API 字节与状态对照通过 24 个用例，包括输出长度、返回值、随机数状态和修改密文/签名。两个参数的完整参数 KAT 均通过。

原始样本、模块、源码快照、构建选项和验证记录保存在工作区外缓存 `/Users/bytedance/Library/Caches/pqforge-arm-optimization/hep-vdoo-bike-deeper/`：`confirmation/kem-05/<参数>/receipt.json`、`optimized/kem-05/kem-05.build.json`、`oracle.json`、`api-diff.json`、`kat.json`。仓库仅保留采用源码、最终 CSV 与双语说明。

求逆多项式移位异或按相邻字合并 NEON 向量，尾部仅在存在进位时访问下一字。该内核与求逆函数通过 90 个 ASan/UBSan 对照，覆盖 0/63/64 位偏移、最高次数边界、单项式求逆和不可逆输入。原生求逆另与冻结模块对照稠密、低次数及非规范输入；见缓存 `sanitize-poly.json` 与 `oracle.json`。

解码计数内核另通过 8 个 ASan/UBSan 对照用例，覆盖环边界、完整计数范围与非规范 syndrome 字节。见缓存 `sanitize-deep.json`。
