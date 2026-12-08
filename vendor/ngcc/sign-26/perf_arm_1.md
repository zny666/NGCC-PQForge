# sign-26 SQIsign2D-push1/2：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-26` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096483196928.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SQIsign2D-push1/2
- 测量的实现版本：参考实现
- 参数集：`SQIsign2D-lvl1`, `SQIsign2D-lvl2`, `SQIsign2D-lvl3`, `SQIsign2D-lvl4`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-26/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SQIsign2D-lvl1` | 测试框架默认配置 | 通过 |
| `SQIsign2D-lvl2` | 测试框架默认配置 | 通过 |
| `SQIsign2D-lvl3` | 测试框架默认配置 | 不匹配 [1] |
| `SQIsign2D-lvl4` | 测试框架默认配置 | 通过 |

[1] 提交的 Test_Vectors/KAT_SIG_SQIsign2D-lvl3.txt 拼接了 level-2 和 level-3 记录（12 条记录中有 10 条使用 level-2 的 676 字节私钥长度，而非 900），因此任何 level-3 构建都无法复现；公钥一致（sign-26/pseudocode.md，差异 2）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SQIsign2D-lvl1` | 密钥生成 | 524.97 M | 195 ms | 5.13 | 195 ms | 100 (5 × 20) |
| `SQIsign2D-lvl1` | 签名 | 559.85 M | 208 ms | 4.81 | 208 ms | 100 (5 × 20) |
| `SQIsign2D-lvl1` | 验签 | 131.84 M | 49 ms | 20.4 | 49 ms | 100 (5 × 20) |
| `SQIsign2D-lvl2` | 密钥生成 | 1.69 G | 627 ms | 1.59 | 627 ms | 100 (5 × 20) |
| `SQIsign2D-lvl2` | 签名 | 2.89 G | 1.07 s | 0.933 | 1.07 s | 100 (5 × 20) |
| `SQIsign2D-lvl2` | 验签 | 400.18 M | 149 ms | 6.72 | 149 ms | 100 (5 × 20) |
| `SQIsign2D-lvl3` | 密钥生成 | 3.96 G | 1.47 s | 0.681 | 1.47 s | 100 (5 × 20) |
| `SQIsign2D-lvl3` | 签名 | 3.87 G | 1.43 s | 0.697 | 1.43 s | 100 (5 × 20) |
| `SQIsign2D-lvl3` | 验签 | 941.11 M | 350 ms | 2.86 | 350 ms | 100 (5 × 20) |
| `SQIsign2D-lvl4` | 密钥生成 | 45.65 G | 16.9 s | 0.0591 | 17 s | 20 (5 × 4) |
| `SQIsign2D-lvl4` | 签名 | 40.22 G | 14.9 s | 0.067 | 14.9 s | 20 (5 × 4) |
| `SQIsign2D-lvl4` | 验签 | 10.17 G | 3.78 s | 0.265 | 3.8 s | 95 (5 × 19) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SQIsign2D-lvl1` | 密钥生成 | 64445160 | 1640 KiB | 2560 KiB |
| `SQIsign2D-lvl1` | 签名 | 64445160 | 2428 KiB | 9948 KiB |
| `SQIsign2D-lvl1` | 验签 | 64445160 | 4628 KiB | 9740 KiB |
| `SQIsign2D-lvl2` | 密钥生成 | 96521832 | 1664 KiB | 2764 KiB |
| `SQIsign2D-lvl2` | 签名 | 96521832 | 2604 KiB | 18008 KiB |
| `SQIsign2D-lvl2` | 验签 | 96521832 | 3600 KiB | 16956 KiB |
| `SQIsign2D-lvl3` | 密钥生成 | 128660584 | 1664 KiB | 2996 KiB |
| `SQIsign2D-lvl3` | 签名 | 128660584 | 2756 KiB | 28808 KiB |
| `SQIsign2D-lvl3` | 验签 | 128660584 | 5192 KiB | 29804 KiB |
| `SQIsign2D-lvl4` | 密钥生成 | 273510704 | 1668 KiB | 3888 KiB |
| `SQIsign2D-lvl4` | 签名 | 273510704 | 5756 KiB | 26504 KiB |
| `SQIsign2D-lvl4` | 验签 | 273510704 | 11380 KiB | 111620 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `SQIsign2D-lvl1` | 64 | 456 | 150 |
| `SQIsign2D-lvl2` | 96 | 676 | 218 |
| `SQIsign2D-lvl3` | 128 | 900 | 293 |
| `SQIsign2D-lvl4` | 262 | 1838 | 593 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；通过 iccs/xof_iccs.c 适配，残留的 NIST SHAKE/AES 代码未使用。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `SQIsign2D-lvl1` | 密钥生成 | 0.0% | 0.6% | drng 727 |
| `SQIsign2D-lvl1` | 签名 | 0.0% | 1.6% | drng 2.24e+03, pseudoXOF 1 |
| `SQIsign2D-lvl1` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `SQIsign2D-lvl2` | 密钥生成 | 0.0% | 0.3% | drng 1.27e+03 |
| `SQIsign2D-lvl2` | 签名 | 0.0% | 0.5% | drng 6.11e+03, pseudoXOF 1.67 |
| `SQIsign2D-lvl2` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `SQIsign2D-lvl3` | 密钥生成 | 0.0% | 0.2% | drng 1.54e+03 |
| `SQIsign2D-lvl3` | 签名 | 0.0% | 1.4% | drng 1.17e+04, pseudoXOF 1 |
| `SQIsign2D-lvl3` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |
| `SQIsign2D-lvl4` | 密钥生成 | 0.0% | 0.1% | drng 4.22e+03 |
| `SQIsign2D-lvl4` | 签名 | 0.0% | 0.1% | drng 9.46e+03, pseudoXOF 1 |
| `SQIsign2D-lvl4` | 验签 | 0.0% | 0.0% | pseudoXOF 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SQIsign2D-lvl1` | KAT 日志（sha256 `1789a9c338e6ff90…`） | `kat/sign-26/SQIsign2D-lvl1.log` |
| `SQIsign2D-lvl1` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl1__keygen.json` |
| `SQIsign2D-lvl1` | 签名计时 | `records/sign-26/SQIsign2D-lvl1__sign.json` |
| `SQIsign2D-lvl1` | 验签计时 | `records/sign-26/SQIsign2D-lvl1__verify.json` |
| `SQIsign2D-lvl1` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl1__keygen.json` |
| `SQIsign2D-lvl1` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl1__sign.json` |
| `SQIsign2D-lvl1` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl1__verify.json` |
| `SQIsign2D-lvl2` | KAT 日志（sha256 `42c9cd5053278b0d…`） | `kat/sign-26/SQIsign2D-lvl2.log` |
| `SQIsign2D-lvl2` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl2__keygen.json` |
| `SQIsign2D-lvl2` | 签名计时 | `records/sign-26/SQIsign2D-lvl2__sign.json` |
| `SQIsign2D-lvl2` | 验签计时 | `records/sign-26/SQIsign2D-lvl2__verify.json` |
| `SQIsign2D-lvl2` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl2__keygen.json` |
| `SQIsign2D-lvl2` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl2__sign.json` |
| `SQIsign2D-lvl2` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl2__verify.json` |
| `SQIsign2D-lvl3` | KAT 日志（sha256 `69ed27e663bac327…`） | `kat/sign-26/SQIsign2D-lvl3.log` |
| `SQIsign2D-lvl3` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl3__keygen.json` |
| `SQIsign2D-lvl3` | 签名计时 | `records/sign-26/SQIsign2D-lvl3__sign.json` |
| `SQIsign2D-lvl3` | 验签计时 | `records/sign-26/SQIsign2D-lvl3__verify.json` |
| `SQIsign2D-lvl3` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl3__keygen.json` |
| `SQIsign2D-lvl3` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl3__sign.json` |
| `SQIsign2D-lvl3` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl3__verify.json` |
| `SQIsign2D-lvl4` | KAT 日志（sha256 `25c5893c06d3664f…`） | `kat/sign-26/SQIsign2D-lvl4.log` |
| `SQIsign2D-lvl4` | 密钥生成计时 | `records/sign-26/SQIsign2D-lvl4__keygen.json` |
| `SQIsign2D-lvl4` | 签名计时 | `records/sign-26/SQIsign2D-lvl4__sign.json` |
| `SQIsign2D-lvl4` | 验签计时 | `records/sign-26/SQIsign2D-lvl4__verify.json` |
| `SQIsign2D-lvl4` | 密钥生成哈希剖析 | `profile/sign-26/SQIsign2D-lvl4__keygen.json` |
| `SQIsign2D-lvl4` | 签名哈希剖析 | `profile/sign-26/SQIsign2D-lvl4__sign.json` |
| `SQIsign2D-lvl4` | 验签哈希剖析 | `profile/sign-26/SQIsign2D-lvl4__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
