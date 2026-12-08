# sign-01 Aigis-Sig+：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-01` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101567126852161536.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Aigis-Sig+
- 测量的实现版本：参考实现
- 参数集：`Aigis-sig1`, `Aigis-sig2`, `Aigis-sig3`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-01/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Aigis-sig1` | 指南配置 | 通过 |
| `Aigis-sig2` | 指南配置 | 通过 |
| `Aigis-sig3` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Aigis-sig1` | 密钥生成 | 564.0 k | 209 µs | 4.78e+03 | 208 µs | 13890 (5 × 2778) |
| `Aigis-sig1` | 签名 | 9.75 M | 3.62 ms | 277 | 3.61 ms | 845 (5 × 169) |
| `Aigis-sig1` | 验签 | 494.1 k | 183 µs | 5.45e+03 | 183 µs | 17070 (5 × 3414) |
| `Aigis-sig2` | 密钥生成 | 1.78 M | 659 µs | 1.52e+03 | 654 µs | 4630 (5 × 926) |
| `Aigis-sig2` | 签名 | 7.50 M | 2.78 ms | 359 | 2.79 ms | 1120 (5 × 224) |
| `Aigis-sig2` | 验签 | 1.68 M | 623 µs | 1.61e+03 | 618 µs | 5085 (5 × 1017) |
| `Aigis-sig3` | 密钥生成 | 5.90 M | 2.19 ms | 457 | 2.19 ms | 1395 (5 × 279) |
| `Aigis-sig3` | 签名 | 8.31 M | 3.08 ms | 324 | 3.07 ms | 1005 (5 × 201) |
| `Aigis-sig3` | 验签 | 5.80 M | 2.15 ms | 465 | 2.15 ms | 1450 (5 × 290) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Aigis-sig1` | 密钥生成 | 43000 | 1440 KiB | 1536 KiB |
| `Aigis-sig1` | 签名 | 43000 | 1472 KiB | 1576 KiB |
| `Aigis-sig1` | 验签 | 43000 | 1512 KiB | 1576 KiB |
| `Aigis-sig2` | 密钥生成 | 44344 | 1444 KiB | 1592 KiB |
| `Aigis-sig2` | 签名 | 44344 | 1520 KiB | 1656 KiB |
| `Aigis-sig2` | 验签 | 44344 | 1588 KiB | 1656 KiB |
| `Aigis-sig3` | 密钥生成 | 43872 | 1456 KiB | 1724 KiB |
| `Aigis-sig3` | 签名 | 43872 | 1660 KiB | 1848 KiB |
| `Aigis-sig3` | 验签 | 43872 | 1780 KiB | 1848 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Aigis-sig1` | 928 | 2800 | 2015（最大值） |
| `Aigis-sig2` | 1824 | 4976 | 4533（最大值） |
| `Aigis-sig3` | 4672 | 8800 | 9134（最大值） |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；自带的 fips202.c 已编译，但从 API 无法到达。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Aigis-sig1` | 密钥生成 | 7.6% | 66% | drng 25, pseudoXOF 2 |
| `Aigis-sig1` | 签名 | 65% | 6.3% | drng 57, pseudoXOF 75, sm3hash 37 |
| `Aigis-sig1` | 验签 | 11% | 63% | drng 21, pseudoXOF 2, sm3hash 1 |
| `Aigis-sig2` | 密钥生成 | 4.4% | 74% | drng 88, pseudoXOF 2 |
| `Aigis-sig2` | 签名 | 57% | 17% | drng 90, pseudoXOF 45, sm3hash 11 |
| `Aigis-sig2` | 验签 | 5.8% | 73% | drng 80, pseudoXOF 2, sm3hash 1 |
| `Aigis-sig3` | 密钥生成 | 5.0% | 75% | drng 293, pseudoXOF 2 |
| `Aigis-sig3` | 签名 | 29% | 51% | drng 278, pseudoXOF 15, pseudohash 2 |
| `Aigis-sig3` | 验签 | 6.0% | 73% | drng 277, pseudoXOF 2, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Aigis-sig1` | KAT 日志（sha256 `78472f66205b0187…`） | `kat/sign-01/Aigis-sig1.log` |
| `Aigis-sig1` | 密钥生成计时 | `records/sign-01/Aigis-sig1__keygen.json` |
| `Aigis-sig1` | 签名计时 | `records/sign-01/Aigis-sig1__sign.json` |
| `Aigis-sig1` | 验签计时 | `records/sign-01/Aigis-sig1__verify.json` |
| `Aigis-sig1` | 密钥生成哈希剖析 | `profile/sign-01/Aigis-sig1__keygen.json` |
| `Aigis-sig1` | 签名哈希剖析 | `profile/sign-01/Aigis-sig1__sign.json` |
| `Aigis-sig1` | 验签哈希剖析 | `profile/sign-01/Aigis-sig1__verify.json` |
| `Aigis-sig2` | KAT 日志（sha256 `f20e1494288c8aa3…`） | `kat/sign-01/Aigis-sig2.log` |
| `Aigis-sig2` | 密钥生成计时 | `records/sign-01/Aigis-sig2__keygen.json` |
| `Aigis-sig2` | 签名计时 | `records/sign-01/Aigis-sig2__sign.json` |
| `Aigis-sig2` | 验签计时 | `records/sign-01/Aigis-sig2__verify.json` |
| `Aigis-sig2` | 密钥生成哈希剖析 | `profile/sign-01/Aigis-sig2__keygen.json` |
| `Aigis-sig2` | 签名哈希剖析 | `profile/sign-01/Aigis-sig2__sign.json` |
| `Aigis-sig2` | 验签哈希剖析 | `profile/sign-01/Aigis-sig2__verify.json` |
| `Aigis-sig3` | KAT 日志（sha256 `e519b919e383ab6a…`） | `kat/sign-01/Aigis-sig3.log` |
| `Aigis-sig3` | 密钥生成计时 | `records/sign-01/Aigis-sig3__keygen.json` |
| `Aigis-sig3` | 签名计时 | `records/sign-01/Aigis-sig3__sign.json` |
| `Aigis-sig3` | 验签计时 | `records/sign-01/Aigis-sig3__verify.json` |
| `Aigis-sig3` | 密钥生成哈希剖析 | `profile/sign-01/Aigis-sig3__keygen.json` |
| `Aigis-sig3` | 签名哈希剖析 | `profile/sign-01/Aigis-sig3__sign.json` |
| `Aigis-sig3` | 验签哈希剖析 | `profile/sign-01/Aigis-sig3__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
