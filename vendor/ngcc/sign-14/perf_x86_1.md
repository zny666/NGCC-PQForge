# sign-14 Lynxer：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-14` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561077990510592.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：Lynxer
- 测量的实现版本：参考实现
- 参数集：`Lynxer-160f`, `Lynxer-160s`, `Lynxer-256f`, `Lynxer-256s`, `Lynxer-384f`, `Lynxer-384s`, `Lynxer-512f`, `Lynxer-512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-14/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Lynxer-160f` | 指南配置 | 通过 |
| `Lynxer-160s` | 指南配置 | 通过 |
| `Lynxer-256f` | 指南配置 | 通过 |
| `Lynxer-256s` | 指南配置 | 通过 |
| `Lynxer-384f` | 指南配置 | 通过 |
| `Lynxer-384s` | 指南配置 | 通过 |
| `Lynxer-512f` | 指南配置 | 通过 |
| `Lynxer-512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `Lynxer-160f` | 密钥生成 | 28.80 M | 13.8 ms | 72.7 | 13.8 ms | 365 (5 × 73) |
| `Lynxer-160f` | 签名 | 533.63 M | 256 ms | 3.9 | 255 ms | 100 (5 × 20) |
| `Lynxer-160f` | 验签 | 470.80 M | 226 ms | 4.42 | 225 ms | 100 (5 × 20) |
| `Lynxer-160s` | 密钥生成 | 28.78 M | 13.7 ms | 72.7 | 13.8 ms | 360 (5 × 72) |
| `Lynxer-160s` | 签名 | 3.82 G | 1.83 s | 0.546 | 1.83 s | 100 (5 × 20) |
| `Lynxer-160s` | 验签 | 3.73 G | 1.79 s | 0.558 | 1.79 s | 100 (5 × 20) |
| `Lynxer-256f` | 密钥生成 | 174.01 M | 83.1 ms | 12 | 83.1 ms | 100 (5 × 20) |
| `Lynxer-256f` | 签名 | 1.55 G | 742 ms | 1.35 | 740 ms | 100 (5 × 20) |
| `Lynxer-256f` | 验签 | 1.18 G | 566 ms | 1.77 | 566 ms | 100 (5 × 20) |
| `Lynxer-256s` | 密钥生成 | 174.00 M | 83.1 ms | 12 | 83.1 ms | 100 (5 × 20) |
| `Lynxer-256s` | 签名 | 10.78 G | 5.17 s | 0.193 | 5.17 s | 100 (5 × 20) |
| `Lynxer-256s` | 验签 | 10.37 G | 4.97 s | 0.201 | 4.97 s | 100 (5 × 20) |
| `Lynxer-384f` | 密钥生成 | 741.32 M | 356 ms | 2.81 | 354 ms | 100 (5 × 20) |
| `Lynxer-384f` | 签名 | 5.16 G | 2.48 s | 0.403 | 2.48 s | 100 (5 × 20) |
| `Lynxer-384f` | 验签 | 3.64 G | 1.74 s | 0.574 | 1.74 s | 100 (5 × 20) |
| `Lynxer-384s` | 密钥生成 | 740.93 M | 357 ms | 2.8 | 354 ms | 100 (5 × 20) |
| `Lynxer-384s` | 签名 | 30.11 G | 14.4 s | 0.0693 | 14.4 s | 60 (5 × 12) |
| `Lynxer-384s` | 验签 | 28.34 G | 13.6 s | 0.0736 | 13.6 s | 65 (5 × 13) |
| `Lynxer-512f` | 密钥生成 | 2.15 G | 1.03 s | 0.967 | 1.04 s | 100 (5 × 20) |
| `Lynxer-512f` | 签名 | 6.77 G | 3.24 s | 0.309 | 3.24 s | 100 (5 × 20) |
| `Lynxer-512f` | 验签 | 2.48 G | 1.19 s | 0.842 | 1.19 s | 100 (5 × 20) |
| `Lynxer-512s` | 密钥生成 | 2.15 G | 1.03 s | 0.967 | 1.04 s | 100 (5 × 20) |
| `Lynxer-512s` | 签名 | 9.33 G | 4.46 s | 0.224 | 4.46 s | 100 (5 × 20) |
| `Lynxer-512s` | 验签 | 4.74 G | 2.28 s | 0.439 | 2.28 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Lynxer-160f` | 密钥生成 | 487477 | 1840 KiB | 2188 KiB |
| `Lynxer-160f` | 签名 | 487477 | 2056 KiB | 2588 KiB |
| `Lynxer-160f` | 验签 | 487477 | 2320 KiB | 2504 KiB |
| `Lynxer-160s` | 密钥生成 | 487477 | 1848 KiB | 2196 KiB |
| `Lynxer-160s` | 签名 | 487477 | 2048 KiB | 5468 KiB |
| `Lynxer-160s` | 验签 | 487477 | 2544 KiB | 5096 KiB |
| `Lynxer-256f` | 密钥生成 | 487493 | 1852 KiB | 2224 KiB |
| `Lynxer-256f` | 签名 | 487493 | 2144 KiB | 3132 KiB |
| `Lynxer-256f` | 验签 | 487493 | 2336 KiB | 2812 KiB |
| `Lynxer-256s` | 密钥生成 | 487493 | 1844 KiB | 2264 KiB |
| `Lynxer-256s` | 签名 | 487493 | 2144 KiB | 11292 KiB |
| `Lynxer-256s` | 验签 | 487493 | 3196 KiB | 11136 KiB |
| `Lynxer-384f` | 密钥生成 | 487493 | 1872 KiB | 2360 KiB |
| `Lynxer-384f` | 签名 | 487493 | 2328 KiB | 4404 KiB |
| `Lynxer-384f` | 验签 | 487493 | 2544 KiB | 4104 KiB |
| `Lynxer-384s` | 密钥生成 | 487493 | 1808 KiB | 2348 KiB |
| `Lynxer-384s` | 签名 | 487493 | 2232 KiB | 19724 KiB |
| `Lynxer-384s` | 验签 | 487493 | 3324 KiB | 19436 KiB |
| `Lynxer-512f` | 密钥生成 | 487517 | 1904 KiB | 2392 KiB |
| `Lynxer-512f` | 签名 | 487517 | 2272 KiB | 5912 KiB |
| `Lynxer-512f` | 验签 | 487517 | 2508 KiB | 5628 KiB |
| `Lynxer-512s` | 密钥生成 | 487517 | 1876 KiB | 2380 KiB |
| `Lynxer-512s` | 签名 | 487517 | 2264 KiB | 33216 KiB |
| `Lynxer-512s` | 验签 | 487517 | 3684 KiB | 33032 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `Lynxer-160f` | 40 | 40 | 5801 |
| `Lynxer-160s` | 40 | 40 | 4607 |
| `Lynxer-256f` | 64 | 64 | 15097 |
| `Lynxer-256s` | 64 | 64 | 12191 |
| `Lynxer-384f` | 96 | 96 | 34109 |
| `Lynxer-384s` | 96 | 96 | 27495 |
| `Lynxer-512f` | 128 | 128 | 61091 |
| `Lynxer-512s` | 128 | 128 | 48879 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**混合**；使用 KAT 所需的 -DXOF_PSEUDO 时，预言机通过 pseudoXOF 实现，PRG 通过 AES/Rijndael/SHACAL-2 实现；源码默认采用自带的 Keccak（绕过 ICCS）。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `Lynxer-160f` | 密钥生成 | 80% | 0.0% | drng 2, pseudoXOF 62 |
| `Lynxer-160f` | 签名 | 14% | 0.0% | drng 1, pseudoXOF 412 |
| `Lynxer-160f` | 验签 | 6.2% | 0.0% | pseudoXOF 88 |
| `Lynxer-160s` | 密钥生成 | 80% | 0.0% | drng 2, pseudoXOF 62 |
| `Lynxer-160s` | 签名 | 3.4% | 0.0% | drng 1, pseudoXOF 3.64e+03 |
| `Lynxer-160s` | 验签 | 1.9% | 0.0% | pseudoXOF 81 |
| `Lynxer-256f` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 123 |
| `Lynxer-256f` | 签名 | 35% | 0.0% | drng 1, pseudoXOF 525 |
| `Lynxer-256f` | 验签 | 16% | 0.0% | pseudoXOF 163 |
| `Lynxer-256s` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 123 |
| `Lynxer-256s` | 签名 | 6.3% | 0.0% | drng 1, pseudoXOF 6.39e+03 |
| `Lynxer-256s` | 验签 | 3.0% | 0.0% | pseudoXOF 150 |
| `Lynxer-384f` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 255 |
| `Lynxer-384f` | 签名 | 44% | 0.0% | drng 1, pseudoXOF 971 |
| `Lynxer-384f` | 验签 | 22% | 0.0% | pseudoXOF 313 |
| `Lynxer-384s` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 255 |
| `Lynxer-384s` | 签名 | 10% | 0.0% | drng 1, pseudoXOF 2.73e+04 |
| `Lynxer-384s` | 验签 | 4.1% | 0.0% | pseudoXOF 294 |
| `Lynxer-512f` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 435 |
| `Lynxer-512f` | 签名 | 96% | 0.0% | drng 1, pseudoXOF 1.55e+03 |
| `Lynxer-512f` | 验签 | 91% | 0.0% | pseudoXOF 512 |
| `Lynxer-512s` | 密钥生成 | 99% | 0.0% | drng 2, pseudoXOF 435 |
| `Lynxer-512s` | 签名 | 83% | 0.0% | drng 1, pseudoXOF 1.21e+04 |
| `Lynxer-512s` | 验签 | 67% | 0.0% | pseudoXOF 486 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Lynxer-160f` | KAT 日志（sha256 `155689537809cc7c…`） | `kat/sign-14/Lynxer-160f.log` |
| `Lynxer-160f` | 密钥生成计时 | `records/sign-14/Lynxer-160f__keygen.json` |
| `Lynxer-160f` | 签名计时 | `records/sign-14/Lynxer-160f__sign.json` |
| `Lynxer-160f` | 验签计时 | `records/sign-14/Lynxer-160f__verify.json` |
| `Lynxer-160f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-160f__keygen.json` |
| `Lynxer-160f` | 签名哈希剖析 | `profile/sign-14/Lynxer-160f__sign.json` |
| `Lynxer-160f` | 验签哈希剖析 | `profile/sign-14/Lynxer-160f__verify.json` |
| `Lynxer-160s` | KAT 日志（sha256 `a0fa2aa9e4c49620…`） | `kat/sign-14/Lynxer-160s.log` |
| `Lynxer-160s` | 密钥生成计时 | `records/sign-14/Lynxer-160s__keygen.json` |
| `Lynxer-160s` | 签名计时 | `records/sign-14/Lynxer-160s__sign.json` |
| `Lynxer-160s` | 验签计时 | `records/sign-14/Lynxer-160s__verify.json` |
| `Lynxer-160s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-160s__keygen.json` |
| `Lynxer-160s` | 签名哈希剖析 | `profile/sign-14/Lynxer-160s__sign.json` |
| `Lynxer-160s` | 验签哈希剖析 | `profile/sign-14/Lynxer-160s__verify.json` |
| `Lynxer-256f` | KAT 日志（sha256 `a160418c14a7444c…`） | `kat/sign-14/Lynxer-256f.log` |
| `Lynxer-256f` | 密钥生成计时 | `records/sign-14/Lynxer-256f__keygen.json` |
| `Lynxer-256f` | 签名计时 | `records/sign-14/Lynxer-256f__sign.json` |
| `Lynxer-256f` | 验签计时 | `records/sign-14/Lynxer-256f__verify.json` |
| `Lynxer-256f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-256f__keygen.json` |
| `Lynxer-256f` | 签名哈希剖析 | `profile/sign-14/Lynxer-256f__sign.json` |
| `Lynxer-256f` | 验签哈希剖析 | `profile/sign-14/Lynxer-256f__verify.json` |
| `Lynxer-256s` | KAT 日志（sha256 `d654147d984c36cb…`） | `kat/sign-14/Lynxer-256s.log` |
| `Lynxer-256s` | 密钥生成计时 | `records/sign-14/Lynxer-256s__keygen.json` |
| `Lynxer-256s` | 签名计时 | `records/sign-14/Lynxer-256s__sign.json` |
| `Lynxer-256s` | 验签计时 | `records/sign-14/Lynxer-256s__verify.json` |
| `Lynxer-256s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-256s__keygen.json` |
| `Lynxer-256s` | 签名哈希剖析 | `profile/sign-14/Lynxer-256s__sign.json` |
| `Lynxer-256s` | 验签哈希剖析 | `profile/sign-14/Lynxer-256s__verify.json` |
| `Lynxer-384f` | KAT 日志（sha256 `4eae1f88b4141b00…`） | `kat/sign-14/Lynxer-384f.log` |
| `Lynxer-384f` | 密钥生成计时 | `records/sign-14/Lynxer-384f__keygen.json` |
| `Lynxer-384f` | 签名计时 | `records/sign-14/Lynxer-384f__sign.json` |
| `Lynxer-384f` | 验签计时 | `records/sign-14/Lynxer-384f__verify.json` |
| `Lynxer-384f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-384f__keygen.json` |
| `Lynxer-384f` | 签名哈希剖析 | `profile/sign-14/Lynxer-384f__sign.json` |
| `Lynxer-384f` | 验签哈希剖析 | `profile/sign-14/Lynxer-384f__verify.json` |
| `Lynxer-384s` | KAT 日志（sha256 `9cd82d176108f1cd…`） | `kat/sign-14/Lynxer-384s.log` |
| `Lynxer-384s` | 密钥生成计时 | `records/sign-14/Lynxer-384s__keygen.json` |
| `Lynxer-384s` | 签名计时 | `records/sign-14/Lynxer-384s__sign.json` |
| `Lynxer-384s` | 验签计时 | `records/sign-14/Lynxer-384s__verify.json` |
| `Lynxer-384s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-384s__keygen.json` |
| `Lynxer-384s` | 签名哈希剖析 | `profile/sign-14/Lynxer-384s__sign.json` |
| `Lynxer-384s` | 验签哈希剖析 | `profile/sign-14/Lynxer-384s__verify.json` |
| `Lynxer-512f` | KAT 日志（sha256 `f6baa4b8fa22180b…`） | `kat/sign-14/Lynxer-512f.log` |
| `Lynxer-512f` | 密钥生成计时 | `records/sign-14/Lynxer-512f__keygen.json` |
| `Lynxer-512f` | 签名计时 | `records/sign-14/Lynxer-512f__sign.json` |
| `Lynxer-512f` | 验签计时 | `records/sign-14/Lynxer-512f__verify.json` |
| `Lynxer-512f` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-512f__keygen.json` |
| `Lynxer-512f` | 签名哈希剖析 | `profile/sign-14/Lynxer-512f__sign.json` |
| `Lynxer-512f` | 验签哈希剖析 | `profile/sign-14/Lynxer-512f__verify.json` |
| `Lynxer-512s` | KAT 日志（sha256 `32fd34fb1cb962d7…`） | `kat/sign-14/Lynxer-512s.log` |
| `Lynxer-512s` | 密钥生成计时 | `records/sign-14/Lynxer-512s__keygen.json` |
| `Lynxer-512s` | 签名计时 | `records/sign-14/Lynxer-512s__sign.json` |
| `Lynxer-512s` | 验签计时 | `records/sign-14/Lynxer-512s__verify.json` |
| `Lynxer-512s` | 密钥生成哈希剖析 | `profile/sign-14/Lynxer-512s__keygen.json` |
| `Lynxer-512s` | 签名哈希剖析 | `profile/sign-14/Lynxer-512s__sign.json` |
| `Lynxer-512s` | 验签哈希剖析 | `profile/sign-14/Lynxer-512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
