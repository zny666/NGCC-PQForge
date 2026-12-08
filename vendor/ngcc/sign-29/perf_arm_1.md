# sign-29 Tins：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-29` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105320595456.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Tins
- 测量的实现版本：参考实现
- 参数集：`Tins128`, `Tins256`, `Tins512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-29/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Tins128` | 测试框架默认配置 | 密码功能失败 [1] |
| `Tins256` | 指南配置 | 通过 |
| `Tins512` | 指南配置 | 通过 |

[1] 密码功能失败：Tins128 验证器用重新计算的哈希覆盖从签名解析的 h_piop，再将其与未初始化的栈缓冲区比较（src/Tins128/SIG_TINS128.c:414-439；Tins256/Tins512 正确），因此结果取决于栈残留内容，本构建拒绝合法签名（sign-29/pseudocode.md，差异 1）。密钥生成与签名正常计时；验签也计时，但每次调用都拒绝合法签名（计为 verify_rejections），因此测量的是有缺陷的验证器。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Tins128` | 密钥生成 | 1.45 M | 539 µs | 1.86e+03 | 537 µs | 5575 (5 × 1115) |
| `Tins128` | 签名 | 1.18 G | 440 ms | 2.27 | 440 ms | 100 (5 × 20) |
| `Tins128` | 验签 | 1.09 G | 406 ms | 2.46 | 406 ms | 100 (5 × 20) |
| `Tins256` | 密钥生成 | 8.17 M | 3.03 ms | 330 | 3.03 ms | 1030 (5 × 206) |
| `Tins256` | 签名 | 4.26 G | 1.58 s | 0.632 | 1.58 s | 100 (5 × 20) |
| `Tins256` | 验签 | 4.19 G | 1.55 s | 0.644 | 1.55 s | 100 (5 × 20) |
| `Tins512` | 密钥生成 | 52.77 M | 19.6 ms | 51.1 | 19.6 ms | 165 (5 × 33) |
| `Tins512` | 签名 | 18.40 G | 6.83 s | 0.146 | 6.81 s | 55 (5 × 11) |
| `Tins512` | 验签 | 18.24 G | 6.78 s | 0.148 | 6.77 s | 55 (5 × 11) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Tins128` | 密钥生成 | 41136 | 1436 KiB | 1520 KiB |
| `Tins128` | 签名 | 41136 | 1456 KiB | 16436 KiB |
| `Tins128` | 验签 | 41136 | 4520 KiB | 14588 KiB |
| `Tins256` | 密钥生成 | 41576 | 1448 KiB | 1592 KiB |
| `Tins256` | 签名 | 41576 | 3568 KiB | 46984 KiB |
| `Tins256` | 验签 | 41576 | 15872 KiB | 46724 KiB |
| `Tins512` | 密钥生成 | 43668 | 1488 KiB | 1864 KiB |
| `Tins512` | 签名 | 43668 | 1800 KiB | 177820 KiB |
| `Tins512` | 验签 | 43668 | 28020 KiB | 138216 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Tins128` | 51 | 32 | 3284（最大值） |
| `Tins256` | 98 | 64 | 13012（最大值） |
| `Tins512` | 195 | 128 | 51187（最大值） |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Tins128` | 密钥生成 | 0.0% | 30% | drng 6 |
| `Tins128` | 签名 | 21% | 25% | drng 5.25e+04, pseudoXOF 9.83e+04, sm3hash 4.92e+04 |
| `Tins128` | 验签 | 22% | 25% | drng 4.91e+04, pseudoXOF 9.8e+04, sm3hash 4.91e+04 |
| `Tins256` | 密钥生成 | 0.0% | 18% | drng 6 |
| `Tins256` | 签名 | 39% | 17% | drng 1.08e+05, pseudoXOF 1.97e+05, pseudohash 9.83e+04 |
| `Tins256` | 验签 | 41% | 16% | drng 9.83e+04, pseudoXOF 1.96e+05, pseudohash 9.83e+04 |
| `Tins512` | 密钥生成 | 0.0% | 11% | drng 6 |
| `Tins512` | 签名 | 57% | 10% | drng 1.93e+05, pseudoXOF 3.85e+05, pseudohash 1.93e+05 |
| `Tins512` | 验签 | 57% | 10% | drng 1.92e+05, pseudoXOF 3.84e+05, pseudohash 1.92e+05 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Tins128` | KAT 日志（sha256 `e93e2f9f45b071cf…`） | `kat/sign-29/Tins128.log` |
| `Tins128` | 密钥生成计时 | `records/sign-29/Tins128__keygen.json` |
| `Tins128` | 签名计时 | `records/sign-29/Tins128__sign.json` |
| `Tins128` | 验签计时 | `records/sign-29/Tins128__verify.json` |
| `Tins128` | 密钥生成哈希剖析 | `profile/sign-29/Tins128__keygen.json` |
| `Tins128` | 签名哈希剖析 | `profile/sign-29/Tins128__sign.json` |
| `Tins128` | 验签哈希剖析 | `profile/sign-29/Tins128__verify.json` |
| `Tins256` | KAT 日志（sha256 `c70f3adbbc00a648…`） | `kat/sign-29/Tins256.log` |
| `Tins256` | 密钥生成计时 | `records/sign-29/Tins256__keygen.json` |
| `Tins256` | 签名计时 | `records/sign-29/Tins256__sign.json` |
| `Tins256` | 验签计时 | `records/sign-29/Tins256__verify.json` |
| `Tins256` | 密钥生成哈希剖析 | `profile/sign-29/Tins256__keygen.json` |
| `Tins256` | 签名哈希剖析 | `profile/sign-29/Tins256__sign.json` |
| `Tins256` | 验签哈希剖析 | `profile/sign-29/Tins256__verify.json` |
| `Tins512` | KAT 日志（sha256 `ffceb53c234fb1e9…`） | `kat/sign-29/Tins512.log` |
| `Tins512` | 密钥生成计时 | `records/sign-29/Tins512__keygen.json` |
| `Tins512` | 签名计时 | `records/sign-29/Tins512__sign.json` |
| `Tins512` | 验签计时 | `records/sign-29/Tins512__verify.json` |
| `Tins512` | 密钥生成哈希剖析 | `profile/sign-29/Tins512__keygen.json` |
| `Tins512` | 签名哈希剖析 | `profile/sign-29/Tins512__sign.json` |
| `Tins512` | 验签哈希剖析 | `profile/sign-29/Tins512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
