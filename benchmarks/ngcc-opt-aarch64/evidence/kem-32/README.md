# QCTM128（kem-32）AArch64 优化

[English](README-en.md) · [最终 CSV](../../comparison.csv) · [源码配置](../../../../vendor/ngcc-opt-aarch64/kem-32/implementation.json)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| QCTM128 | 1.62x | 15 |

系统化矩阵将每个原始行展开为 19 个循环移位行。采用实现按 19 位块提取、旋转和写入，显式处理跨 64 位边界与末字填充；97,109 个行共享连续存储区，行指针交换后仍通过原始基址释放。块秩计算使用栈上字数组与前向消元，保留秩值和原有枢轴搜索顺序。系统化消元复用每四行的 16 种 XOR 组合，19 个枢轴最多取五个组合。长行 XOR 使用 AdvSIMD 汇编，覆盖完整 64 位字及精确尾部。

| 操作 | 参考均值（ms） | 优化均值（ms） | 耗时降低 |
| --- | ---: | ---: | ---: |
| keygen | 7809.292 | 3713.052 | 52.45% |
| encaps | 2.555 | 2.580 | -0.96% |
| decaps | 817.879 | 819.791 | -0.23% |
| end_to_end | 8629.726 | 4535.423 | 47.44% |

每侧 15 个样本，逐样本交替顺序配对，参考端为同轮新构建的 `Reference_Implementation`，采用端为 `AArch64_Assembly`。两端 C 编译选项均为 Clang、`-O2 -fwrapv -fno-strict-aliasing -march=armv8.4-a+crypto+sha3`。Apple M4 Pro/macOS、API 单线程、未硬绑核。端到端为每个样本 keygen、encaps、decaps 之和；均值耗时降低 47.44%，中位数降低 49.01%，CPU 均值降低 47.40%。CSV 使用 µs，P95 使用最近秩，标准差为样本标准差，周期按 4.5 GHz 估算。Overview 使用各平台已发布参考表作为分母，配对收益使用本轮参考样本作为分母。

矩阵 ASan/UBSan 对照通过 24,480 次块秩比较、384 次系统化比较（含 203 次失败路径），覆盖 1、3、7、19、31、63、64、65 位块、跨字边界、非零填充位、零矩阵与退化矩阵。XOR 通过 402 次保护页边界检查和 12 次 ABI 检查。完整 API 对照通过三个种子的 21 个用例，逐字节比较公钥、私钥、密文和共享秘密，检查返回值、输出长度、每个 API 后的 DRNG/AES CTR DRBG 状态及后续随机字节，并覆盖密文修改和长度异常。两端均通过全部 10 条 QCTM128 KAT，生成文件摘要一致；15 对测量的完整公钥与密文校验和逐对一致。

覆盖范围为 QCTM128；QCTM256、QCTM512 继续使用参考实现。采用配置新增 QCTM128 的四行操作统计。

证据缓存：`<cache>/pqforge-arm-optimization/qctm128-deep`。`pairs/candidate/QCTM128/receipt.json` 与两份原始样本记录 Wall/CPU 测量；`build/` 记录两端模块、构建选项和源码摘要；`kat/` 保存完整 KAT；`check-receipt.json`、`check.log`、`api-diff.json`、`abi.json` 保存验证结果。仓库保留采用源码、最终 CSV 与双语说明。
