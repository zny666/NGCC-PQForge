# HEP-QC（kem-17）优化说明

[English](README-en.md) · [最终 CSV](../../comparison.csv) · [源码配置](../../../../vendor/ngcc-opt-aarch64/kem-17/implementation.json)

hep-qc-5 与 hep-qc-7 的 PMULL/Karatsuba 多项式乘法将叶子阈值调整为 16 个字，按乘积对角线在 SIMD 寄存器中累加，减少中间访存，保留原有模约减和尾字掩码。列置换逐行生成完整 64 位输出字，四路展开位收集，临时区从整张矩阵缩为一行。长输出 XOF 直接复用输出前缀刷新状态，保持提交实现的 26 字节刷新宽度与剩余上下文内容；三块 SM3 输入的后两块全零时使用专用零块汇编。208 字节上下文的小输出 XOF 另识别固定尾块，使用预展开消息调度的 64 轮汇编；完整比较 64 字节后才启用，任意非匹配输入使用通用压缩。二进制矩阵乘法按 64 字缓存四行的 16 种 GF(2) 组合，供所有输出行复用，减少重复源扫描；保持原有非零输出累加，输入输出重叠时调用原函数。其他参数沿用原有接入。

| 参数 | 端到端均值提升 | 中位数提升 | 每侧样本数 |
| --- | ---: | ---: | ---: |
| hep-qc-5 | 1.172× | 1.210× | 15 |
| hep-qc-7 | 1.191× | 1.226× | 15 |

提升倍数相对任务开始时冻结的 AArch64 采用实现。每侧交替顺序配对测量，消息长度 56 字节，API 单线程，Apple M4 Pro/macOS。端到端为同一样本三项 API 操作耗时之和。CSV 使用 µs，cycle 按 4.5 GHz 估算。

原生内核对照通过 160 个边界及随机用例；完整 API 字节与状态对照通过 24 个用例，包括输出长度、返回值、随机数状态和修改密文/签名。两个参数的完整参数 KAT 均通过。

原始样本、模块、源码快照、构建选项和验证记录保存在工作区外缓存 `/Users/bytedance/Library/Caches/pqforge-arm-optimization/hep-vdoo-bike-deeper/`：`confirmation/kem-17/<参数>/receipt.json`、`optimized/kem-17/kem-17.build.json`、`oracle.json`、`api-diff.json`、`kat.json`。仓库仅保留采用源码、最终 CSV 与双语说明。

AddressSanitizer 与 UBSan 对照另通过 16 个用例，覆盖别名和非规范高位输入；记录见缓存 `sanitize-hep.json`。

零块 SM3 汇编通过 160 个任意初始状态对照用例，覆盖 0、1、2、3、8 个块；XOF 对照另覆盖全零、非零及近零上下文尾部和 0–513 字节输出边界。见缓存 `validate-zero.json` 与 `oracle.json`。

列置换内核另通过 6 个 ASan/UBSan 对照用例，覆盖恒等、逆序和随机列置换。见缓存 `sanitize-deep.json`。

分块二进制矩阵乘法另通过 10 个 ASan/UBSan 标量对照，覆盖零矩阵、单位矩阵、随机矩阵、非规范字节、非零输出累加与输入输出别名。见缓存 `validate-matrix.json`。

固定尾块 SM3 汇编另通过 256 个任意初始状态对照；XOF 对照包括尾部最后字节非零的回退输入。见缓存 `validate-fixed-tail.json`。
