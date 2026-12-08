# sign-30 TRINE：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-30` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105463201792.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：TRINE
- 测量的实现版本：参考实现
- 参数集：`TRINE-128-Balanced`, `TRINE-128-ShortSig`, `TRINE-256-Balanced`, `TRINE-256-ShortSig`, `TRINE-512-Balanced`, `TRINE-512-ShortSig`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-30/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `TRINE-128-Balanced` | 指南配置 | 通过 |
| `TRINE-128-ShortSig` | 指南配置 | 通过 |
| `TRINE-256-Balanced` | 测试框架默认配置 | 超时 [1] |
| `TRINE-256-ShortSig` | 指南配置 | 通过 |
| `TRINE-512-Balanced` | 测试框架默认配置 | 超时 [1] |
| `TRINE-512-ShortSig` | 测试框架默认配置 | 超时 [1] |

[1] 仅 KAT 超时：ICCS 构建缓冲整个签名转录并在末尾哈希（level 512 每个签名达数百 MB，见 sign-30/pseudocode.md），因此在有负载的机器上，即使缩减 KAT 运行也会超时；其余三个 TRINE 实例通过。时限为 4 小时的单记录检查复现了这三个实例提交的首条 KAT 记录（通过；日志在 performance/data/x86_1/katcheck/）。arm_1 上仅 TRINE-512-Balanced 超时；相同的单记录检查在那里也通过（performance/data/arm_1/katcheck/）。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `TRINE-128-Balanced` | 密钥生成 | 9.54 M | 4.56 ms | 219 | 4.56 ms | 1070 (5 × 214) |
| `TRINE-128-Balanced` | 签名 | 39.46 G | 18.9 s | 0.0528 | 18.9 s | 45 (5 × 9) |
| `TRINE-128-Balanced` | 验签 | 25.46 G | 12.2 s | 0.0819 | 12.2 s | 70 (5 × 14) |
| `TRINE-128-ShortSig` | 密钥生成 | 19.87 M | 9.49 ms | 105 | 9.49 ms | 520 (5 × 104) |
| `TRINE-128-ShortSig` | 签名 | 18.23 G | 8.74 s | 0.114 | 8.74 s | 95 (5 × 19) |
| `TRINE-128-ShortSig` | 验签 | 8.77 G | 4.21 s | 0.238 | 4.21 s | 100 (5 × 20) |
| `TRINE-256-Balanced` | 密钥生成 | 56.62 M | 27.1 ms | 36.9 | 27.1 ms | 185 (5 × 37) |
| `TRINE-256-Balanced` | 签名 | 534.99 G | 256 s | 0.00391 | 247 s | 3 (3 × 1) |
| `TRINE-256-Balanced` | 验签 | 329.94 G | 158 s | 0.00635 | 158 s | 5 (5 × 1) |
| `TRINE-256-ShortSig` | 密钥生成 | 125.49 M | 60.4 ms | 16.5 | 60.4 ms | 100 (5 × 20) |
| `TRINE-256-ShortSig` | 签名 | 158.21 G | 75.9 s | 0.0132 | 75.9 s | 10 (5 × 2) |
| `TRINE-256-ShortSig` | 验签 | 58.42 G | 28 s | 0.0357 | 28 s | 30 (5 × 6) |
| `TRINE-512-Balanced` | 密钥生成 | 991.87 M | 475 ms | 2.1 | 475 ms | 100 (5 × 20) |
| `TRINE-512-Balanced` | 签名 | 8385.08 G | 4e+03 s | 0.00025 | 4e+03 s | 1 (1 × 1) |
| `TRINE-512-Balanced` | 验签 | 5525.78 G | 2.64e+03 s | 0.000379 | 2.64e+03 s | 1 (1 × 1) |
| `TRINE-512-ShortSig` | 密钥生成 | 2.25 G | 1.08 s | 0.926 | 1.08 s | 100 (5 × 20) |
| `TRINE-512-ShortSig` | 签名 | 3367.79 G | 1.61e+03 s | 0.000622 | 1.61e+03 s | 1 (1 × 1) |
| `TRINE-512-ShortSig` | 验签 | 1560.87 G | 745 s | 0.00134 | 745 s | 1 (1 × 1) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `TRINE-128-Balanced` | 密钥生成 | 50845 | 1712 KiB | 1968 KiB |
| `TRINE-128-Balanced` | 签名 | 50845 | 1852 KiB | 8584 KiB |
| `TRINE-128-Balanced` | 验签 | 50845 | 2828 KiB | 7232 KiB |
| `TRINE-128-ShortSig` | 密钥生成 | 51205 | 1772 KiB | 2080 KiB |
| `TRINE-128-ShortSig` | 签名 | 51205 | 2004 KiB | 6624 KiB |
| `TRINE-128-ShortSig` | 验签 | 51205 | 2080 KiB | 5208 KiB |
| `TRINE-256-Balanced` | 密钥生成 | – | 1844 KiB | 2412 KiB |
| `TRINE-256-Balanced` | 签名 | – | 2196 KiB | 87828 KiB |
| `TRINE-256-Balanced` | 验签 | – | 27624 KiB | 87436 KiB |
| `TRINE-256-ShortSig` | 密钥生成 | 53829 | 1744 KiB | 3372 KiB |
| `TRINE-256-ShortSig` | 签名 | 53829 | 2372 KiB | 41740 KiB |
| `TRINE-256-ShortSig` | 验签 | 53829 | 13284 KiB | 41268 KiB |
| `TRINE-512-Balanced` | 密钥生成 | – | 1760 KiB | 9640 KiB |
| `TRINE-512-Balanced` | 签名 | – | 2764 KiB | 1370616 KiB |
| `TRINE-512-Balanced` | 验签 | – | 15008 KiB | 1374708 KiB |
| `TRINE-512-ShortSig` | 密钥生成 | – | 1724 KiB | 17352 KiB |
| `TRINE-512-ShortSig` | 签名 | – | 5088 KiB | 633364 KiB |
| `TRINE-512-ShortSig` | 验签 | – | 9992 KiB | 637392 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `TRINE-128-Balanced` | 16004 | 32 | 3156 |
| `TRINE-128-ShortSig` | 63920 | 32 | 1652 |
| `TRINE-256-Balanced` | 96064 | 64 | 11712 |
| `TRINE-256-ShortSig` | 384064 | 64 | 5968 |
| `TRINE-512-Balanced` | 797290 | 128 | 46565 |
| `TRINE-512-ShortSig` | 3188776 | 128 | 23672 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；使用 -DUSE_ICCS（也可选择 SHA3 构建）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `TRINE-128-Balanced` | 密钥生成 | 64% | 0.1% | drng 1, pseudoXOF 29 |
| `TRINE-128-Balanced` | 签名 | 16% | 0.0% | drng 2, pseudoXOF 1.7e+03, sm3hash 1 |
| `TRINE-128-Balanced` | 验签 | 16% | 0.0% | pseudoXOF 1.06e+03, sm3hash 1 |
| `TRINE-128-ShortSig` | 密钥生成 | 35% | 0.0% | drng 1, pseudoXOF 83 |
| `TRINE-128-ShortSig` | 签名 | 16% | 0.0% | drng 2, pseudoXOF 775, sm3hash 1 |
| `TRINE-128-ShortSig` | 验签 | 16% | 0.0% | pseudoXOF 326, sm3hash 1 |
| `TRINE-256-Balanced` | 密钥生成 | 46% | 0.0% | drng 1, pseudoXOF 37 |
| `TRINE-256-Balanced` | 签名 | 7.1% | 0.0% | drng 2, pseudoXOF 3.54e+03, pseudohash 1 |
| `TRINE-256-Balanced` | 验签 | 6.8% | 0.0% | pseudoXOF 2.19e+03, pseudohash 1 |
| `TRINE-256-ShortSig` | 密钥生成 | 25% | 0.0% | drng 1, pseudoXOF 109 |
| `TRINE-256-ShortSig` | 签名 | 9.2% | 0.0% | drng 2, pseudoXOF 1.54e+03, pseudohash 1 |
| `TRINE-256-ShortSig` | 验签 | 8.8% | 0.0% | pseudoXOF 533, pseudohash 1 |
| `TRINE-512-Balanced` | 密钥生成 | 57% | 0.0% | drng 1, pseudoXOF 47 |
| `TRINE-512-Balanced` | 签名 | 2.5% | 0.0% | drng 2, pseudoXOF 7.56e+03, pseudohash 1 |
| `TRINE-512-Balanced` | 验签 | 2.5% | 0.0% | pseudoXOF 4.6e+03, pseudohash 1 |
| `TRINE-512-ShortSig` | 密钥生成 | 27% | 0.0% | drng 1, pseudoXOF 137 |
| `TRINE-512-ShortSig` | 签名 | 2.5% | 0.0% | drng 2, pseudoXOF 3.31e+03, pseudohash 1 |
| `TRINE-512-ShortSig` | 验签 | 2.5% | 0.0% | pseudoXOF 1.21e+03, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `TRINE-128-Balanced` | KAT 日志（sha256 `de04dec3db84fdb9…`） | `kat/sign-30/TRINE-128-Balanced.log` |
| `TRINE-128-Balanced` | 密钥生成计时 | `records/sign-30/TRINE-128-Balanced__keygen.json` |
| `TRINE-128-Balanced` | 签名计时 | `records/sign-30/TRINE-128-Balanced__sign.json` |
| `TRINE-128-Balanced` | 验签计时 | `records/sign-30/TRINE-128-Balanced__verify.json` |
| `TRINE-128-Balanced` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-128-Balanced__keygen.json` |
| `TRINE-128-Balanced` | 签名哈希剖析 | `profile/sign-30/TRINE-128-Balanced__sign.json` |
| `TRINE-128-Balanced` | 验签哈希剖析 | `profile/sign-30/TRINE-128-Balanced__verify.json` |
| `TRINE-128-ShortSig` | KAT 日志（sha256 `441f4563c576ff3b…`） | `kat/sign-30/TRINE-128-ShortSig.log` |
| `TRINE-128-ShortSig` | 密钥生成计时 | `records/sign-30/TRINE-128-ShortSig__keygen.json` |
| `TRINE-128-ShortSig` | 签名计时 | `records/sign-30/TRINE-128-ShortSig__sign.json` |
| `TRINE-128-ShortSig` | 验签计时 | `records/sign-30/TRINE-128-ShortSig__verify.json` |
| `TRINE-128-ShortSig` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-128-ShortSig__keygen.json` |
| `TRINE-128-ShortSig` | 签名哈希剖析 | `profile/sign-30/TRINE-128-ShortSig__sign.json` |
| `TRINE-128-ShortSig` | 验签哈希剖析 | `profile/sign-30/TRINE-128-ShortSig__verify.json` |
| `TRINE-256-Balanced` | KAT 日志（sha256 `8a9d645ae0473cbe…`） | `kat/sign-30/TRINE-256-Balanced.log` |
| `TRINE-256-Balanced` | 密钥生成计时 | `records/sign-30/TRINE-256-Balanced__keygen.json` |
| `TRINE-256-Balanced` | 签名计时 | `records/sign-30/TRINE-256-Balanced__sign.json` |
| `TRINE-256-Balanced` | 验签计时 | `records/sign-30/TRINE-256-Balanced__verify.json` |
| `TRINE-256-Balanced` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-256-Balanced__keygen.json` |
| `TRINE-256-Balanced` | 签名哈希剖析 | `profile/sign-30/TRINE-256-Balanced__sign.json` |
| `TRINE-256-Balanced` | 验签哈希剖析 | `profile/sign-30/TRINE-256-Balanced__verify.json` |
| `TRINE-256-ShortSig` | KAT 日志（sha256 `e5f2432da30f4a9f…`） | `kat/sign-30/TRINE-256-ShortSig.log` |
| `TRINE-256-ShortSig` | 密钥生成计时 | `records/sign-30/TRINE-256-ShortSig__keygen.json` |
| `TRINE-256-ShortSig` | 签名计时 | `records/sign-30/TRINE-256-ShortSig__sign.json` |
| `TRINE-256-ShortSig` | 验签计时 | `records/sign-30/TRINE-256-ShortSig__verify.json` |
| `TRINE-256-ShortSig` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-256-ShortSig__keygen.json` |
| `TRINE-256-ShortSig` | 签名哈希剖析 | `profile/sign-30/TRINE-256-ShortSig__sign.json` |
| `TRINE-256-ShortSig` | 验签哈希剖析 | `profile/sign-30/TRINE-256-ShortSig__verify.json` |
| `TRINE-512-Balanced` | KAT 日志（sha256 `bfa4cfcf64503204…`） | `kat/sign-30/TRINE-512-Balanced.log` |
| `TRINE-512-Balanced` | 密钥生成计时 | `records/sign-30/TRINE-512-Balanced__keygen.json` |
| `TRINE-512-Balanced` | 签名计时 | `records/sign-30/TRINE-512-Balanced__sign.json` |
| `TRINE-512-Balanced` | 验签计时 | `records/sign-30/TRINE-512-Balanced__verify.json` |
| `TRINE-512-Balanced` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-512-Balanced__keygen.json` |
| `TRINE-512-Balanced` | 签名哈希剖析 | `profile/sign-30/TRINE-512-Balanced__sign.json` |
| `TRINE-512-Balanced` | 验签哈希剖析 | `profile/sign-30/TRINE-512-Balanced__verify.json` |
| `TRINE-512-ShortSig` | KAT 日志（sha256 `3db85609c95c76ac…`） | `kat/sign-30/TRINE-512-ShortSig.log` |
| `TRINE-512-ShortSig` | 密钥生成计时 | `records/sign-30/TRINE-512-ShortSig__keygen.json` |
| `TRINE-512-ShortSig` | 签名计时 | `records/sign-30/TRINE-512-ShortSig__sign.json` |
| `TRINE-512-ShortSig` | 验签计时 | `records/sign-30/TRINE-512-ShortSig__verify.json` |
| `TRINE-512-ShortSig` | 密钥生成哈希剖析 | `profile/sign-30/TRINE-512-ShortSig__keygen.json` |
| `TRINE-512-ShortSig` | 签名哈希剖析 | `profile/sign-30/TRINE-512-ShortSig__sign.json` |
| `TRINE-512-ShortSig` | 验签哈希剖析 | `profile/sign-30/TRINE-512-ShortSig__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
