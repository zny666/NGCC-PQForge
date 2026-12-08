# sign-15 MORNING-ATLAS：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-15` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561078120534016.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：MORNING-ATLAS
- 测量的实现版本：参考实现
- 参数集：`lwrdsa128`, `lwrdsa192`, `lwrdsa256`, `lwrdsa512`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-15/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `lwrdsa128` | 测试框架默认配置 | 溢出 [1] |
| `lwrdsa192` | 测试框架默认配置 | 溢出 [1] |
| `lwrdsa256` | 测试框架默认配置 | 溢出 [1] |
| `lwrdsa512` | 测试框架默认配置 | 溢出 [1] |

[1] 溢出：sig_sign 返回并写出的签名比声明的最大 sn 长度最多多 64 字节（已确认问题 sign-15-1，堆越界泄露）；计时使用 4 KiB 保护缓冲区并记录超出长度。此外，sig_verify 首次接受合法签名，后续调用却拒绝完全相同且未修改的输入。因此验签耗时对应判定不一致的调用（每条记录以 verify_rejections 计数）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `lwrdsa128` | 密钥生成 | 2.49 M | 924 µs | 1.08e+03 | 924 µs | 3320 (5 × 664) |
| `lwrdsa128` | 签名 | 3.39 M | 1.26 ms | 794 | 1.26 ms | 2390 (5 × 478) |
| `lwrdsa128` | 验签 | 2.57 M | 955 µs | 1.05e+03 | 955 µs | 3280 (5 × 656) |
| `lwrdsa192` | 密钥生成 | 5.93 M | 2.2 ms | 455 | 2.19 ms | 1420 (5 × 284) |
| `lwrdsa192` | 签名 | 7.75 M | 2.88 ms | 348 | 2.86 ms | 1095 (5 × 219) |
| `lwrdsa192` | 验签 | 6.10 M | 2.26 ms | 442 | 2.26 ms | 1395 (5 × 279) |
| `lwrdsa256` | 密钥生成 | 3.48 M | 1.29 ms | 775 | 1.29 ms | 1815 (5 × 363) |
| `lwrdsa256` | 签名 | 9.43 M | 3.5 ms | 286 | 3.5 ms | 700 (5 × 140) |
| `lwrdsa256` | 验签 | 3.62 M | 1.34 ms | 744 | 1.34 ms | 1855 (5 × 371) |
| `lwrdsa512` | 密钥生成 | 10.35 M | 3.84 ms | 260 | 3.84 ms | 635 (5 × 127) |
| `lwrdsa512` | 签名 | 35.69 M | 13.2 ms | 75.5 | 13.2 ms | 190 (5 × 38) |
| `lwrdsa512` | 验签 | 10.83 M | 4.02 ms | 249 | 4.02 ms | 625 (5 × 125) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `lwrdsa128` | 密钥生成 | 35468 | 1436 KiB | 1548 KiB |
| `lwrdsa128` | 签名 | 35468 | 3508 KiB | 3620 KiB |
| `lwrdsa128` | 验签 | 35468 | 1532 KiB | 1600 KiB |
| `lwrdsa192` | 密钥生成 | 31332 | 1428 KiB | 1596 KiB |
| `lwrdsa192` | 签名 | 31332 | 3560 KiB | 3692 KiB |
| `lwrdsa192` | 验签 | 31332 | 1604 KiB | 1672 KiB |
| `lwrdsa256` | 密钥生成 | 31604 | 1436 KiB | 1608 KiB |
| `lwrdsa256` | 签名 | 31604 | 1544 KiB | 1708 KiB |
| `lwrdsa256` | 验签 | 31604 | 1632 KiB | 1696 KiB |
| `lwrdsa512` | 密钥生成 | 33404 | 1448 KiB | 1760 KiB |
| `lwrdsa512` | 签名 | 33404 | 1692 KiB | 1940 KiB |
| `lwrdsa512` | 验签 | 33404 | 1868 KiB | 1940 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `lwrdsa128` | 1328 | 2128 | 2081 |
| `lwrdsa192` | 2112 | 3152 | 3365 |
| `lwrdsa256` | 2848 | 4016 | 4656 |
| `lwrdsa512` | 6688 | 7920 | 10081 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `lwrdsa128` | 密钥生成 | 86% | 0.2% | drng 1, pseudoXOF 62 |
| `lwrdsa128` | 签名 | 74% | 0.0% | pseudoXOF 62 |
| `lwrdsa128` | 验签 | 84% | 0.0% | pseudoXOF 57 |
| `lwrdsa192` | 密钥生成 | 86% | 0.1% | drng 1, pseudoXOF 142 |
| `lwrdsa192` | 签名 | 75% | 0.0% | pseudoXOF 143 |
| `lwrdsa192` | 验签 | 85% | 0.0% | pseudoXOF 134 |
| `lwrdsa256` | 密钥生成 | 67% | 0.1% | drng 1, pseudoXOF 72 |
| `lwrdsa256` | 签名 | 42% | 0.0% | pseudoXOF 81 |
| `lwrdsa256` | 验签 | 65% | 0.0% | pseudoXOF 59 |
| `lwrdsa512` | 密钥生成 | 65% | 0.0% | drng 1, pseudoXOF 86 |
| `lwrdsa512` | 签名 | 52% | 0.0% | pseudoXOF 227 |
| `lwrdsa512` | 验签 | 62% | 0.0% | pseudoXOF 59 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `lwrdsa128` | KAT 日志（sha256 `bc08acca98ef36d5…`） | `kat/sign-15/lwrdsa128.log` |
| `lwrdsa128` | 密钥生成计时 | `records/sign-15/lwrdsa128__keygen.json` |
| `lwrdsa128` | 签名计时 | `records/sign-15/lwrdsa128__sign.json` |
| `lwrdsa128` | 验签计时 | `records/sign-15/lwrdsa128__verify.json` |
| `lwrdsa128` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa128__keygen.json` |
| `lwrdsa128` | 签名哈希剖析 | `profile/sign-15/lwrdsa128__sign.json` |
| `lwrdsa128` | 验签哈希剖析 | `profile/sign-15/lwrdsa128__verify.json` |
| `lwrdsa192` | KAT 日志（sha256 `b250523772e37f23…`） | `kat/sign-15/lwrdsa192.log` |
| `lwrdsa192` | 密钥生成计时 | `records/sign-15/lwrdsa192__keygen.json` |
| `lwrdsa192` | 签名计时 | `records/sign-15/lwrdsa192__sign.json` |
| `lwrdsa192` | 验签计时 | `records/sign-15/lwrdsa192__verify.json` |
| `lwrdsa192` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa192__keygen.json` |
| `lwrdsa192` | 签名哈希剖析 | `profile/sign-15/lwrdsa192__sign.json` |
| `lwrdsa192` | 验签哈希剖析 | `profile/sign-15/lwrdsa192__verify.json` |
| `lwrdsa256` | KAT 日志（sha256 `d0adf95410eb90ac…`） | `kat/sign-15/lwrdsa256.log` |
| `lwrdsa256` | 密钥生成计时 | `records/sign-15/lwrdsa256__keygen.json` |
| `lwrdsa256` | 签名计时 | `records/sign-15/lwrdsa256__sign.json` |
| `lwrdsa256` | 验签计时 | `records/sign-15/lwrdsa256__verify.json` |
| `lwrdsa256` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa256__keygen.json` |
| `lwrdsa256` | 签名哈希剖析 | `profile/sign-15/lwrdsa256__sign.json` |
| `lwrdsa256` | 验签哈希剖析 | `profile/sign-15/lwrdsa256__verify.json` |
| `lwrdsa512` | KAT 日志（sha256 `86ce37323564f7d4…`） | `kat/sign-15/lwrdsa512.log` |
| `lwrdsa512` | 密钥生成计时 | `records/sign-15/lwrdsa512__keygen.json` |
| `lwrdsa512` | 签名计时 | `records/sign-15/lwrdsa512__sign.json` |
| `lwrdsa512` | 验签计时 | `records/sign-15/lwrdsa512__verify.json` |
| `lwrdsa512` | 密钥生成哈希剖析 | `profile/sign-15/lwrdsa512__keygen.json` |
| `lwrdsa512` | 签名哈希剖析 | `profile/sign-15/lwrdsa512__sign.json` |
| `lwrdsa512` | 验签哈希剖析 | `profile/sign-15/lwrdsa512__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
