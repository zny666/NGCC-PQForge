# Chinith（sign-05）优化证据

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| sm4th_d3_128f_loose | 12.22x | 9 |
| sm4th_d3_128f_tight | 2.91x | 9 |
| sm4th_d3_128s_loose | 13.78x | 9 |
| sm4th_d3_128s_tight | 0.73x | 9 |
| sm4th_em_d2_128f_loose | 15.42x | 9 |
| sm4th_em_d2_128f_tight | 0.74x | 9 |
| sm4th_em_d2_128s_loose | 13.28x | 9 |
| sm4th_em_d2_128s_tight | 0.53x | 9 |
| ublockith_d3_256f | 1.11x | 9 |
| ublockith_d3_256s | 0.68x | 9 |
| ublockith_em_d3_256f | 0.90x | 9 |
| ublockith_em_d3_256s | 0.70x | 9 |
| vistrutith_d3_512f | 25.43x | 9 |
| vistrutith_d3_512s | 25.49x | 3 |

采纳评估中，全部 14 个参数相对任务开始时冻结的已优化 AArch64 基线，端到端 WALL 均值和中位数加速比均达到 1.5x；上表则相对无优化参考基线。

## 集成优化

- 保留 PMULL/Karatsuba 字段乘法与原始约简多项式。
- SM4：寄存器内半字节表将原始 GF(256) 表示映射到 AES 字段，通过 AESE 实现求逆，保留原始仿射变换。
- Vistrutith：以 AESE/AESMC 替换软件 AES 轮，保留密钥顺序、末轮语义和计数器构造。
- uBlock：通过 NEON 寄存器半字节表实现原始代换与扩散。
- tight SM4/uBlock：四个独立 Ballet 密钥使用两组 NEON 向量展开和加密；SHA3 XAR 融合异或与旋转，uBlock 承诺流和长输出流复用密钥调度。
- H1 使用四个独立 SM3 状态，保持原始 HMAC、pseudohash512/1024 级联和域字节。H2_3 试探哈希共享相同前缀状态，保留小端试探计数器、域 11 和原始 XOF 第一块后缀。
- tight SM4 d3 仅通过 once 初始化缓存公开线性映射系数的共轭；见证字节嵌入保持算术路径。

[配置](../../../../vendor/ngcc-opt-aarch64/sign-05/implementation.json)列出各参数的源码替换项。owned 汇编入口为 `asm/inverse_sm4.S` 和 `asm/sm3.S`。指令特性要求：`FEAT_PMULL`、`FEAT_AES`、`FEAT_SHA3`。

## 测量口径

Apple M4 Pro、arm64、macOS 26.5.1。单工作线程通过 `python3 tools/quiet_command.py --cores 4 --duty 1 -- ...` 串行运行，构建使用一个编译任务。13 个参数采用三批配对，每批两侧各三个样本；按用户要求，Vistrutith 512s 仅保留首个完整配对批次，两侧各三个样本。消息长度为 56 字节，批次交替基线与优化实现的运行顺序。

端到端时间为密钥生成、签名与验证耗时之和。采纳评估中，均值加速比为两侧端到端 WALL 均值之比，中位数加速比为两侧端到端 WALL 中位数之比，分母使用 `baseline.json` 冻结的任务开始时已优化模块。上方权威表则相对无优化参考基线，取分量均值之和的比值。

| 参数 | 每侧样本数 | WALL 均值加速比 | WALL 中位数加速比 |
| --- | ---: | ---: | ---: |
| `sm4th_em_d2_128f_loose` | 9 | 43.0403x | 49.2791x |
| `sm4th_d3_128f_loose` | 9 | 35.6258x | 32.9241x |
| `sm4th_d3_128f_tight` | 9 | 2.3605x | 2.4274x |
| `sm4th_d3_128s_loose` | 9 | 38.9033x | 40.9506x |
| `sm4th_d3_128s_tight` | 9 | 2.1689x | 2.1732x |
| `sm4th_em_d2_128f_tight` | 9 | 2.2284x | 2.5134x |
| `sm4th_em_d2_128s_loose` | 9 | 40.0902x | 40.4255x |
| `sm4th_em_d2_128s_tight` | 9 | 2.1582x | 2.2535x |
| `ublockith_d3_256f` | 9 | 2.5393x | 2.4527x |
| `ublockith_d3_256s` | 9 | 2.3580x | 2.3597x |
| `ublockith_em_d3_256f` | 9 | 2.2028x | 2.3447x |
| `ublockith_em_d3_256s` | 9 | 2.6066x | 2.5002x |
| `vistrutith_d3_512f` | 9 | 98.9193x | 111.3254x |
| `vistrutith_d3_512s` | 3 | 96.4211x | 96.5467x |

## 验证与产物

最终全参数重建前冻结整个 owned 源码组。全部正式配对运行通过内置验证和基于公开输出字节的比对。定向哈希尾部、H1 与已修改 PRG 路径差分通过 9,310 项检查，记录绑定测试脚本、成功执行及日志、构建报告、模块与源码闭包。

本组测量输出保存在外部 cache。

Cache：`<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/chinith`

- `parent-confirmation.json`：全部 14 项结果及证据哈希。
- `final/group-freeze.json`：完整 owned 源码组文件哈希。
- `baseline/build/sign-05.build.json`、`final/build/sign-05.build.json`：两侧构建记录。
- `final/target-diff.json`、`final/target-diff-execution/`：定向差分及绑定执行产物。
- `final/pairs/<parameter>/receipt.json`：配对记录、原始测量与公开输出证据。

冻结组 SHA-256：`4c93f5b545ff8508bdda4bd5f565301a7f6d8b6e7e1f4d7b45671dcf36550bb8`。
