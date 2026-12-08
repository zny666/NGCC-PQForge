# sign-28 SYDO：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `sign-28` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561105194766336.html)

独立测量，按 NICCS x86 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SYDO
- 测量的实现版本：参考实现
- 参数集：`sydo_160f`, `sydo_160s`, `sydo_256f`, `sydo_256s`, `sydo_512f`, `sydo_512s`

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

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-28/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `sydo_160f` | 指南配置 | 通过 |
| `sydo_160s` | 指南配置 | 通过 |
| `sydo_256f` | 指南配置 | 通过 |
| `sydo_256s` | 指南配置 | 通过 |
| `sydo_512f` | 指南配置 | 通过 |
| `sydo_512s` | 指南配置 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `sydo_160f` | 密钥生成 | 901.2 k | 430 µs | 2.32e+03 | 430 µs | 11240 (5 × 2248) |
| `sydo_160f` | 签名 | 443.76 M | 212 ms | 4.71 | 212 ms | 100 (5 × 20) |
| `sydo_160f` | 验签 | 449.76 M | 217 ms | 4.62 | 215 ms | 100 (5 × 20) |
| `sydo_160s` | 密钥生成 | 901.6 k | 431 µs | 2.32e+03 | 431 µs | 11195 (5 × 2239) |
| `sydo_160s` | 签名 | 1.12 G | 537 ms | 1.86 | 537 ms | 100 (5 × 20) |
| `sydo_160s` | 验签 | 1.11 G | 529 ms | 1.89 | 529 ms | 100 (5 × 20) |
| `sydo_256f` | 密钥生成 | 1.60 M | 763 µs | 1.31e+03 | 763 µs | 6325 (5 × 1265) |
| `sydo_256f` | 签名 | 967.48 M | 466 ms | 2.14 | 464 ms | 100 (5 × 20) |
| `sydo_256f` | 验签 | 1.00 G | 481 ms | 2.08 | 478 ms | 100 (5 × 20) |
| `sydo_256s` | 密钥生成 | 1.60 M | 763 µs | 1.31e+03 | 763 µs | 6405 (5 × 1281) |
| `sydo_256s` | 签名 | 2.40 G | 1.16 s | 0.865 | 1.16 s | 100 (5 × 20) |
| `sydo_256s` | 验签 | 2.43 G | 1.17 s | 0.856 | 1.17 s | 100 (5 × 20) |
| `sydo_512f` | 密钥生成 | 577.0 k | 276 µs | 3.62e+03 | 277 µs | 17220 (5 × 3444) |
| `sydo_512f` | 签名 | 2.49 G | 1.2 s | 0.833 | 1.2 s | 100 (5 × 20) |
| `sydo_512f` | 验签 | 2.65 G | 1.27 s | 0.787 | 1.27 s | 100 (5 × 20) |
| `sydo_512s` | 密钥生成 | 570.3 k | 273 µs | 3.66e+03 | 273 µs | 16530 (5 × 3306) |
| `sydo_512s` | 签名 | 4.30 G | 2.07 s | 0.482 | 2.08 s | 100 (5 × 20) |
| `sydo_512s` | 验签 | 4.36 G | 2.1 s | 0.477 | 2.1 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `sydo_160f` | 密钥生成 | 269273 | 1804 KiB | 1872 KiB |
| `sydo_160f` | 签名 | 269273 | 1808 KiB | 4076 KiB |
| `sydo_160f` | 验签 | 269273 | 2156 KiB | 3668 KiB |
| `sydo_160s` | 密钥生成 | 269273 | 1764 KiB | 1896 KiB |
| `sydo_160s` | 签名 | 269273 | 1808 KiB | 6396 KiB |
| `sydo_160s` | 验签 | 269273 | 2188 KiB | 6024 KiB |
| `sydo_256f` | 密钥生成 | 269273 | 1816 KiB | 1916 KiB |
| `sydo_256f` | 签名 | 269273 | 1820 KiB | 6512 KiB |
| `sydo_256f` | 验签 | 269273 | 2272 KiB | 6300 KiB |
| `sydo_256s` | 密钥生成 | 269273 | 1772 KiB | 1896 KiB |
| `sydo_256s` | 签名 | 269273 | 1820 KiB | 12576 KiB |
| `sydo_256s` | 验签 | 269273 | 2328 KiB | 12404 KiB |
| `sydo_512f` | 密钥生成 | 269273 | 1880 KiB | 1944 KiB |
| `sydo_512f` | 签名 | 269273 | 1844 KiB | 18240 KiB |
| `sydo_512f` | 验签 | 269273 | 2252 KiB | 18004 KiB |
| `sydo_512s` | 密钥生成 | 269273 | 1852 KiB | 1916 KiB |
| `sydo_512s` | 签名 | 269273 | 1820 KiB | 42596 KiB |
| `sydo_512s` | 验签 | 269273 | 2404 KiB | 42404 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `sydo_160f` | 80 | 174 | 6724 |
| `sydo_160s` | 80 | 174 | 5428 |
| `sydo_256f` | 128 | 278 | 17604 |
| `sydo_256s` | 128 | 278 | 14444 |
| `sydo_512f` | 246 | 534 | 67716 |
| `sydo_512s` | 246 | 534 | 56672 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**混合**；哈希通过 pseudoXOF 实现，PRG 采用自带的 AES/Rijndael 和基于 BLAKE2s 轮函数的密码。

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `sydo_160f` | 密钥生成 | 1.3% | 0.7% | drng 1, pseudoXOF 8 |
| `sydo_160f` | 签名 | 2.1% | 0.0% | drng 1, pseudoXOF 35.4 |
| `sydo_160f` | 验签 | 2.1% | 0.0% | pseudoXOF 25 |
| `sydo_160s` | 密钥生成 | 1.3% | 0.7% | drng 1, pseudoXOF 8 |
| `sydo_160s` | 签名 | 5.3% | 0.0% | drng 1, pseudoXOF 1.71e+03 |
| `sydo_160s` | 验签 | 4.5% | 0.0% | pseudoXOF 19 |
| `sydo_256f` | 密钥生成 | 1.1% | 0.4% | drng 1, pseudoXOF 12 |
| `sydo_256f` | 签名 | 2.5% | 0.0% | drng 1, pseudoXOF 50 |
| `sydo_256f` | 验签 | 2.5% | 0.0% | pseudoXOF 37 |
| `sydo_256s` | 密钥生成 | 1.1% | 0.4% | drng 1, pseudoXOF 12 |
| `sydo_256s` | 签名 | 5.5% | 0.0% | drng 1, pseudoXOF 145 |
| `sydo_256s` | 验签 | 5.4% | 0.0% | pseudoXOF 28 |
| `sydo_512f` | 密钥生成 | 12% | 1.6% | drng 1, pseudoXOF 23 |
| `sydo_512f` | 签名 | 7.8% | 0.0% | drng 1, pseudoXOF 97.3 |
| `sydo_512f` | 验签 | 7.4% | 0.0% | pseudoXOF 69 |
| `sydo_512s` | 密钥生成 | 11% | 1.6% | drng 1, pseudoXOF 23 |
| `sydo_512s` | 签名 | 26% | 0.0% | drng 1, pseudoXOF 2.98e+03 |
| `sydo_512s` | 验签 | 24% | 0.0% | pseudoXOF 51 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `sydo_160f` | KAT 日志（sha256 `2bf6097e2c78f39a…`） | `kat/sign-28/sydo_160f.log` |
| `sydo_160f` | 密钥生成计时 | `records/sign-28/sydo_160f__keygen.json` |
| `sydo_160f` | 签名计时 | `records/sign-28/sydo_160f__sign.json` |
| `sydo_160f` | 验签计时 | `records/sign-28/sydo_160f__verify.json` |
| `sydo_160f` | 密钥生成哈希剖析 | `profile/sign-28/sydo_160f__keygen.json` |
| `sydo_160f` | 签名哈希剖析 | `profile/sign-28/sydo_160f__sign.json` |
| `sydo_160f` | 验签哈希剖析 | `profile/sign-28/sydo_160f__verify.json` |
| `sydo_160s` | KAT 日志（sha256 `074c21af4137e488…`） | `kat/sign-28/sydo_160s.log` |
| `sydo_160s` | 密钥生成计时 | `records/sign-28/sydo_160s__keygen.json` |
| `sydo_160s` | 签名计时 | `records/sign-28/sydo_160s__sign.json` |
| `sydo_160s` | 验签计时 | `records/sign-28/sydo_160s__verify.json` |
| `sydo_160s` | 密钥生成哈希剖析 | `profile/sign-28/sydo_160s__keygen.json` |
| `sydo_160s` | 签名哈希剖析 | `profile/sign-28/sydo_160s__sign.json` |
| `sydo_160s` | 验签哈希剖析 | `profile/sign-28/sydo_160s__verify.json` |
| `sydo_256f` | KAT 日志（sha256 `b0647264ed92bf7c…`） | `kat/sign-28/sydo_256f.log` |
| `sydo_256f` | 密钥生成计时 | `records/sign-28/sydo_256f__keygen.json` |
| `sydo_256f` | 签名计时 | `records/sign-28/sydo_256f__sign.json` |
| `sydo_256f` | 验签计时 | `records/sign-28/sydo_256f__verify.json` |
| `sydo_256f` | 密钥生成哈希剖析 | `profile/sign-28/sydo_256f__keygen.json` |
| `sydo_256f` | 签名哈希剖析 | `profile/sign-28/sydo_256f__sign.json` |
| `sydo_256f` | 验签哈希剖析 | `profile/sign-28/sydo_256f__verify.json` |
| `sydo_256s` | KAT 日志（sha256 `4b89775e4fd29635…`） | `kat/sign-28/sydo_256s.log` |
| `sydo_256s` | 密钥生成计时 | `records/sign-28/sydo_256s__keygen.json` |
| `sydo_256s` | 签名计时 | `records/sign-28/sydo_256s__sign.json` |
| `sydo_256s` | 验签计时 | `records/sign-28/sydo_256s__verify.json` |
| `sydo_256s` | 密钥生成哈希剖析 | `profile/sign-28/sydo_256s__keygen.json` |
| `sydo_256s` | 签名哈希剖析 | `profile/sign-28/sydo_256s__sign.json` |
| `sydo_256s` | 验签哈希剖析 | `profile/sign-28/sydo_256s__verify.json` |
| `sydo_512f` | KAT 日志（sha256 `801ca661746d20c3…`） | `kat/sign-28/sydo_512f.log` |
| `sydo_512f` | 密钥生成计时 | `records/sign-28/sydo_512f__keygen.json` |
| `sydo_512f` | 签名计时 | `records/sign-28/sydo_512f__sign.json` |
| `sydo_512f` | 验签计时 | `records/sign-28/sydo_512f__verify.json` |
| `sydo_512f` | 密钥生成哈希剖析 | `profile/sign-28/sydo_512f__keygen.json` |
| `sydo_512f` | 签名哈希剖析 | `profile/sign-28/sydo_512f__sign.json` |
| `sydo_512f` | 验签哈希剖析 | `profile/sign-28/sydo_512f__verify.json` |
| `sydo_512s` | KAT 日志（sha256 `31c1983d7fa39ac0…`） | `kat/sign-28/sydo_512s.log` |
| `sydo_512s` | 密钥生成计时 | `records/sign-28/sydo_512s__keygen.json` |
| `sydo_512s` | 签名计时 | `records/sign-28/sydo_512s__sign.json` |
| `sydo_512s` | 验签计时 | `records/sign-28/sydo_512s__verify.json` |
| `sydo_512s` | 密钥生成哈希剖析 | `profile/sign-28/sydo_512s__keygen.json` |
| `sydo_512s` | 签名哈希剖析 | `profile/sign-28/sydo_512s__sign.json` |
| `sydo_512s` | 验签哈希剖析 | `profile/sign-28/sydo_512s__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
