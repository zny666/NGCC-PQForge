# sign-13 GreatWall Signature Algorithm：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-13` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077852098560.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：GreatWall Signature Algorithm
- 测量的实现版本：参考实现
- 参数集：`GreatWall128f`, `GreatWall128s`, `GreatWall192f`, `GreatWall192s`, `GreatWall256f`, `GreatWall256s`, `GreatWall512f`, `GreatWall512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-13/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `GreatWall128f` | 测试框架默认配置 | 通过 |
| `GreatWall128s` | 测试框架默认配置 | 通过 |
| `GreatWall192f` | 测试框架默认配置 | 通过 |
| `GreatWall192s` | 测试框架默认配置 | 通过 |
| `GreatWall256f` | 测试框架默认配置 | 通过 |
| `GreatWall256s` | 测试框架默认配置 | 通过 |
| `GreatWall512f` | 测试框架默认配置 | 通过 |
| `GreatWall512s` | 测试框架默认配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `GreatWall128f` | 密钥生成 | 5.88 M | 2.81 ms | 356 | 2.81 ms | 5440 (5 × 1088) |
| `GreatWall128f` | 签名 | 137.40 M | 65.7 ms | 15.2 | 65.7 ms | 100 (5 × 20) |
| `GreatWall128f` | 验签 | 101.83 M | 48.6 ms | 20.6 | 48.6 ms | 105 (5 × 21) |
| `GreatWall128s` | 密钥生成 | 5.89 M | 2.84 ms | 352 | 2.82 ms | 5350 (5 × 1070) |
| `GreatWall128s` | 签名 | 632.05 M | 304 ms | 3.29 | 301 ms | 100 (5 × 20) |
| `GreatWall128s` | 验签 | 538.77 M | 257 ms | 3.88 | 257 ms | 100 (5 × 20) |
| `GreatWall192f` | 密钥生成 | 13.49 M | 6.45 ms | 155 | 6.44 ms | 635 (5 × 127) |
| `GreatWall192f` | 签名 | 450.19 M | 217 ms | 4.61 | 216 ms | 100 (5 × 20) |
| `GreatWall192f` | 验签 | 311.50 M | 149 ms | 6.71 | 149 ms | 100 (5 × 20) |
| `GreatWall192s` | 密钥生成 | 13.54 M | 6.47 ms | 155 | 6.47 ms | 630 (5 × 126) |
| `GreatWall192s` | 签名 | 1.95 G | 938 ms | 1.07 | 940 ms | 100 (5 × 20) |
| `GreatWall192s` | 验签 | 1.81 G | 867 ms | 1.15 | 864 ms | 100 (5 × 20) |
| `GreatWall256f` | 密钥生成 | 27.35 M | 13.1 ms | 76.5 | 13.1 ms | 360 (5 × 72) |
| `GreatWall256f` | 签名 | 1.04 G | 502 ms | 1.99 | 499 ms | 100 (5 × 20) |
| `GreatWall256f` | 验签 | 699.87 M | 336 ms | 2.98 | 334 ms | 100 (5 × 20) |
| `GreatWall256s` | 密钥生成 | 27.36 M | 13.1 ms | 76.5 | 13.1 ms | 360 (5 × 72) |
| `GreatWall256s` | 签名 | 3.65 G | 1.75 s | 0.57 | 1.75 s | 100 (5 × 20) |
| `GreatWall256s` | 验签 | 3.30 G | 1.58 s | 0.633 | 1.58 s | 100 (5 × 20) |
| `GreatWall512f` | 密钥生成 | 121.94 M | 58.5 ms | 17.1 | 58.5 ms | 210 (5 × 42) |
| `GreatWall512f` | 签名 | 9.92 G | 4.74 s | 0.211 | 4.74 s | 100 (5 × 20) |
| `GreatWall512f` | 验签 | 5.91 G | 2.83 s | 0.353 | 2.84 s | 100 (5 × 20) |
| `GreatWall512s` | 密钥生成 | 121.91 M | 58.5 ms | 17.1 | 58.5 ms | 210 (5 × 42) |
| `GreatWall512s` | 签名 | 24.65 G | 11.8 s | 0.0846 | 11.8 s | 75 (5 × 15) |
| `GreatWall512s` | 验签 | 20.69 G | 9.92 s | 0.101 | 9.92 s | 90 (5 × 18) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `GreatWall128f` | 密钥生成 | 232617 | 1788 KiB | 1940 KiB |
| `GreatWall128f` | 签名 | 232617 | 1856 KiB | 2368 KiB |
| `GreatWall128f` | 验签 | 232617 | 2208 KiB | 2360 KiB |
| `GreatWall128s` | 密钥生成 | 231553 | 1780 KiB | 1948 KiB |
| `GreatWall128s` | 签名 | 231553 | 1824 KiB | 4836 KiB |
| `GreatWall128s` | 验签 | 231553 | 1992 KiB | 4536 KiB |
| `GreatWall192f` | 密钥生成 | 236377 | 1804 KiB | 1932 KiB |
| `GreatWall192f` | 签名 | 236377 | 1856 KiB | 3044 KiB |
| `GreatWall192f` | 验签 | 236377 | 2216 KiB | 2680 KiB |
| `GreatWall192s` | 密钥生成 | 236433 | 1812 KiB | 1960 KiB |
| `GreatWall192s` | 签名 | 236433 | 1832 KiB | 11296 KiB |
| `GreatWall192s` | 验签 | 236433 | 2112 KiB | 10904 KiB |
| `GreatWall256f` | 密钥生成 | 318657 | 1804 KiB | 1968 KiB |
| `GreatWall256f` | 签名 | 318657 | 1904 KiB | 4196 KiB |
| `GreatWall256f` | 验签 | 318657 | 2316 KiB | 3524 KiB |
| `GreatWall256s` | 密钥生成 | 318977 | 1812 KiB | 2012 KiB |
| `GreatWall256s` | 签名 | 318977 | 1888 KiB | 17748 KiB |
| `GreatWall256s` | 验签 | 318977 | 2328 KiB | 17148 KiB |
| `GreatWall512f` | 密钥生成 | 447001 | 1860 KiB | 2212 KiB |
| `GreatWall512f` | 签名 | 447001 | 2100 KiB | 11372 KiB |
| `GreatWall512f` | 验签 | 447001 | 3208 KiB | 10156 KiB |
| `GreatWall512s` | 密钥生成 | 449169 | 1848 KiB | 2152 KiB |
| `GreatWall512s` | 签名 | 449169 | 2052 KiB | 76928 KiB |
| `GreatWall512s` | 验签 | 449169 | 3196 KiB | 75688 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `GreatWall128f` | 36 | 36 | 3396 |
| `GreatWall128s` | 36 | 36 | 2758 |
| `GreatWall192f` | 50 | 50 | 8012 |
| `GreatWall192s` | 50 | 50 | 6804 |
| `GreatWall256f` | 66 | 66 | 14260 |
| `GreatWall256s` | 66 | 66 | 12236 |
| `GreatWall512f` | 132 | 132 | 57812 |
| `GreatWall512s` | 132 | 132 | 50012 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**绕过 ICCS**；采用自带的 XKCP Keccak 和 AES-CTR PRG，未附带 auxfunc.c。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `GreatWall128f` | 密钥生成 | 0.0% | 0.4% | drng 4.12 |
| `GreatWall128f` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall128f` | 验签 | 0.0% | 0.0% | – |
| `GreatWall128s` | 密钥生成 | 0.0% | 0.4% | drng 4.12 |
| `GreatWall128s` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall128s` | 验签 | 0.0% | 0.0% | – |
| `GreatWall192f` | 密钥生成 | 0.0% | 0.2% | drng 3.9 |
| `GreatWall192f` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall192f` | 验签 | 0.0% | 0.0% | – |
| `GreatWall192s` | 密钥生成 | 0.0% | 0.2% | drng 3.9 |
| `GreatWall192s` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall192s` | 验签 | 0.0% | 0.0% | – |
| `GreatWall256f` | 密钥生成 | 0.0% | 0.1% | drng 4.44 |
| `GreatWall256f` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall256f` | 验签 | 0.0% | 0.0% | – |
| `GreatWall256s` | 密钥生成 | 0.0% | 0.1% | drng 4.44 |
| `GreatWall256s` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall256s` | 验签 | 0.0% | 0.0% | – |
| `GreatWall512f` | 密钥生成 | 0.0% | 0.1% | drng 4.57 |
| `GreatWall512f` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall512f` | 验签 | 0.0% | 0.0% | – |
| `GreatWall512s` | 密钥生成 | 0.0% | 0.1% | drng 4.57 |
| `GreatWall512s` | 签名 | 0.0% | 0.0% | drng 1 |
| `GreatWall512s` | 验签 | 0.0% | 0.0% | – |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `GreatWall128f` | KAT 日志（sha256 `806e3897a6245839…`） | `kat/sign-13/GreatWall128f.log` |
| `GreatWall128f` | 密钥生成计时 | `records/sign-13/GreatWall128f__keygen.json` |
| `GreatWall128f` | 签名计时 | `records/sign-13/GreatWall128f__sign.json` |
| `GreatWall128f` | 验签计时 | `records/sign-13/GreatWall128f__verify.json` |
| `GreatWall128f` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall128f__keygen.json` |
| `GreatWall128f` | 签名哈希剖析 | `profile/sign-13/GreatWall128f__sign.json` |
| `GreatWall128f` | 验签哈希剖析 | `profile/sign-13/GreatWall128f__verify.json` |
| `GreatWall128s` | KAT 日志（sha256 `e131e2d63901312e…`） | `kat/sign-13/GreatWall128s.log` |
| `GreatWall128s` | 密钥生成计时 | `records/sign-13/GreatWall128s__keygen.json` |
| `GreatWall128s` | 签名计时 | `records/sign-13/GreatWall128s__sign.json` |
| `GreatWall128s` | 验签计时 | `records/sign-13/GreatWall128s__verify.json` |
| `GreatWall128s` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall128s__keygen.json` |
| `GreatWall128s` | 签名哈希剖析 | `profile/sign-13/GreatWall128s__sign.json` |
| `GreatWall128s` | 验签哈希剖析 | `profile/sign-13/GreatWall128s__verify.json` |
| `GreatWall192f` | KAT 日志（sha256 `9ebb4cbdfbb76453…`） | `kat/sign-13/GreatWall192f.log` |
| `GreatWall192f` | 密钥生成计时 | `records/sign-13/GreatWall192f__keygen.json` |
| `GreatWall192f` | 签名计时 | `records/sign-13/GreatWall192f__sign.json` |
| `GreatWall192f` | 验签计时 | `records/sign-13/GreatWall192f__verify.json` |
| `GreatWall192f` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall192f__keygen.json` |
| `GreatWall192f` | 签名哈希剖析 | `profile/sign-13/GreatWall192f__sign.json` |
| `GreatWall192f` | 验签哈希剖析 | `profile/sign-13/GreatWall192f__verify.json` |
| `GreatWall192s` | KAT 日志（sha256 `95220c8477f94df0…`） | `kat/sign-13/GreatWall192s.log` |
| `GreatWall192s` | 密钥生成计时 | `records/sign-13/GreatWall192s__keygen.json` |
| `GreatWall192s` | 签名计时 | `records/sign-13/GreatWall192s__sign.json` |
| `GreatWall192s` | 验签计时 | `records/sign-13/GreatWall192s__verify.json` |
| `GreatWall192s` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall192s__keygen.json` |
| `GreatWall192s` | 签名哈希剖析 | `profile/sign-13/GreatWall192s__sign.json` |
| `GreatWall192s` | 验签哈希剖析 | `profile/sign-13/GreatWall192s__verify.json` |
| `GreatWall256f` | KAT 日志（sha256 `43b21cace030fd54…`） | `kat/sign-13/GreatWall256f.log` |
| `GreatWall256f` | 密钥生成计时 | `records/sign-13/GreatWall256f__keygen.json` |
| `GreatWall256f` | 签名计时 | `records/sign-13/GreatWall256f__sign.json` |
| `GreatWall256f` | 验签计时 | `records/sign-13/GreatWall256f__verify.json` |
| `GreatWall256f` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall256f__keygen.json` |
| `GreatWall256f` | 签名哈希剖析 | `profile/sign-13/GreatWall256f__sign.json` |
| `GreatWall256f` | 验签哈希剖析 | `profile/sign-13/GreatWall256f__verify.json` |
| `GreatWall256s` | KAT 日志（sha256 `3716fa72e725e5b8…`） | `kat/sign-13/GreatWall256s.log` |
| `GreatWall256s` | 密钥生成计时 | `records/sign-13/GreatWall256s__keygen.json` |
| `GreatWall256s` | 签名计时 | `records/sign-13/GreatWall256s__sign.json` |
| `GreatWall256s` | 验签计时 | `records/sign-13/GreatWall256s__verify.json` |
| `GreatWall256s` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall256s__keygen.json` |
| `GreatWall256s` | 签名哈希剖析 | `profile/sign-13/GreatWall256s__sign.json` |
| `GreatWall256s` | 验签哈希剖析 | `profile/sign-13/GreatWall256s__verify.json` |
| `GreatWall512f` | KAT 日志（sha256 `91811d84adca092d…`） | `kat/sign-13/GreatWall512f.log` |
| `GreatWall512f` | 密钥生成计时 | `records/sign-13/GreatWall512f__keygen.json` |
| `GreatWall512f` | 签名计时 | `records/sign-13/GreatWall512f__sign.json` |
| `GreatWall512f` | 验签计时 | `records/sign-13/GreatWall512f__verify.json` |
| `GreatWall512f` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall512f__keygen.json` |
| `GreatWall512f` | 签名哈希剖析 | `profile/sign-13/GreatWall512f__sign.json` |
| `GreatWall512f` | 验签哈希剖析 | `profile/sign-13/GreatWall512f__verify.json` |
| `GreatWall512s` | KAT 日志（sha256 `2d5b89d84136e860…`） | `kat/sign-13/GreatWall512s.log` |
| `GreatWall512s` | 密钥生成计时 | `records/sign-13/GreatWall512s__keygen.json` |
| `GreatWall512s` | 签名计时 | `records/sign-13/GreatWall512s__sign.json` |
| `GreatWall512s` | 验签计时 | `records/sign-13/GreatWall512s__verify.json` |
| `GreatWall512s` | 密钥生成哈希剖析 | `profile/sign-13/GreatWall512s__keygen.json` |
| `GreatWall512s` | 签名哈希剖析 | `profile/sign-13/GreatWall512s__sign.json` |
| `GreatWall512s` | 验签哈希剖析 | `profile/sign-13/GreatWall512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
