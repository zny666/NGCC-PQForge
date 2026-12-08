# kem-12 CTL Algorithm：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-12` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844426498048.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：CTL Algorithm
- 测量的实现版本：参考实现
- 参数集：`CTL-257-512`, `CTL-769-1024`, `CTL-3329-2048`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 12th Gen Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 频率 | 最高 2.10 GHz，调速器为 performance，关闭 turbo，关闭 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 测量活动开始 / 结束（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-12/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `CTL-257-512` | 指南 | PASS |
| `CTL-769-1024` | 指南 | PASS |
| `CTL-3329-2048` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `CTL-257-512` | keygen | 17.76 M | 8.48 ms | 118 | 8.49 ms | 595 (5 × 119) |
| `CTL-257-512` | enc | 61.0 k | 29.1 µs | 3.43e+04 | 29.1 µs | 100000 (5 × 20000) |
| `CTL-257-512` | dec | 349.0 k | 167 µs | 6e+03 | 167 µs | 28460 (5 × 5692) |
| `CTL-769-1024` | keygen | 79.80 M | 38.2 ms | 26.2 | 38.2 ms | 155 (5 × 31) |
| `CTL-769-1024` | enc | 113.7 k | 54.3 µs | 1.84e+04 | 54.3 µs | 80625 (5 × 16125) |
| `CTL-769-1024` | dec | 711.3 k | 340 µs | 2.94e+03 | 340 µs | 14345 (5 × 2869) |
| `CTL-3329-2048` | keygen | 2.15 G | 1.03 s | 0.967 | 1.04 s | 100 (5 × 20) |
| `CTL-3329-2048` | enc | 11.91 M | 5.72 ms | 175 | 5.72 ms | 880 (5 × 176) |
| `CTL-3329-2048` | dec | 79.73 M | 38.4 ms | 26 | 38.4 ms | 135 (5 × 27) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `CTL-257-512` | keygen | 391997 | 2496 KiB | 2940 KiB |
| `CTL-257-512` | enc | 391997 | 2768 KiB | 2944 KiB |
| `CTL-257-512` | dec | 391997 | 2780 KiB | 2952 KiB |
| `CTL-769-1024` | keygen | 392261 | 2504 KiB | 3012 KiB |
| `CTL-769-1024` | enc | 392261 | 2820 KiB | 3000 KiB |
| `CTL-769-1024` | dec | 392261 | 2888 KiB | 3032 KiB |
| `CTL-3329-2048` | keygen | 392317 | 2528 KiB | 6432 KiB |
| `CTL-3329-2048` | enc | 392317 | 4292 KiB | 4580 KiB |
| `CTL-3329-2048` | dec | 392317 | 4324 KiB | 4648 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `CTL-257-512` | 521 | 2953 | 473 | 16 |
| `CTL-769-1024` | 1230 | 6030 | 1006 | 32 |
| `CTL-3329-2048` | 3009 | 15617 | 2353 | 48 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — sha3.c 包装函数没有置换，且未被使用

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `CTL-257-512` | keygen | 8.4% | 0.0% | drng 1, pseudoXOF 257 |
| `CTL-257-512` | enc | 12% | 10% | drng 1, pseudoXOF 3 |
| `CTL-257-512` | dec | 6.2% | 0.0% | pseudoXOF 4 |
| `CTL-769-1024` | keygen | 2.5% | 0.0% | drng 1, pseudoXOF 337 |
| `CTL-769-1024` | enc | 10% | 4.0% | drng 1, pseudoXOF 2, sm3hash 1 |
| `CTL-769-1024` | dec | 5.1% | 0.0% | pseudoXOF 3, sm3hash 1 |
| `CTL-3329-2048` | keygen | 0.1% | 0.0% | drng 1, pseudoXOF 260 |
| `CTL-3329-2048` | enc | 0.4% | 0.1% | drng 1, pseudoXOF 3 |
| `CTL-3329-2048` | dec | 0.3% | 0.0% | pseudoXOF 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `CTL-257-512` | KAT 日志（sha256 `6d4cbf596edd6540…`） | `kat/kem-12/CTL-257-512.log` |
| `CTL-257-512` | 解封装计时 | `records/kem-12/CTL-257-512__dec.json` |
| `CTL-257-512` | 封装计时 | `records/kem-12/CTL-257-512__enc.json` |
| `CTL-257-512` | 密钥生成计时 | `records/kem-12/CTL-257-512__keygen.json` |
| `CTL-257-512` | 解封装哈希剖析 | `profile/kem-12/CTL-257-512__dec.json` |
| `CTL-257-512` | 封装哈希剖析 | `profile/kem-12/CTL-257-512__enc.json` |
| `CTL-257-512` | 密钥生成哈希剖析 | `profile/kem-12/CTL-257-512__keygen.json` |
| `CTL-769-1024` | KAT 日志（sha256 `a90c0b008f11c9dd…`） | `kat/kem-12/CTL-769-1024.log` |
| `CTL-769-1024` | 解封装计时 | `records/kem-12/CTL-769-1024__dec.json` |
| `CTL-769-1024` | 封装计时 | `records/kem-12/CTL-769-1024__enc.json` |
| `CTL-769-1024` | 密钥生成计时 | `records/kem-12/CTL-769-1024__keygen.json` |
| `CTL-769-1024` | 解封装哈希剖析 | `profile/kem-12/CTL-769-1024__dec.json` |
| `CTL-769-1024` | 封装哈希剖析 | `profile/kem-12/CTL-769-1024__enc.json` |
| `CTL-769-1024` | 密钥生成哈希剖析 | `profile/kem-12/CTL-769-1024__keygen.json` |
| `CTL-3329-2048` | KAT 日志（sha256 `d6c583cccfe71aa0…`） | `kat/kem-12/CTL-3329-2048.log` |
| `CTL-3329-2048` | 解封装计时 | `records/kem-12/CTL-3329-2048__dec.json` |
| `CTL-3329-2048` | 封装计时 | `records/kem-12/CTL-3329-2048__enc.json` |
| `CTL-3329-2048` | 密钥生成计时 | `records/kem-12/CTL-3329-2048__keygen.json` |
| `CTL-3329-2048` | 解封装哈希剖析 | `profile/kem-12/CTL-3329-2048__dec.json` |
| `CTL-3329-2048` | 封装哈希剖析 | `profile/kem-12/CTL-3329-2048__enc.json` |
| `CTL-3329-2048` | 密钥生成哈希剖析 | `profile/kem-12/CTL-3329-2048__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
