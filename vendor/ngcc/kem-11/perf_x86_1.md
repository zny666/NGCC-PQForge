# kem-11 COMPASS-KEM：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-11` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844283891712.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：COMPASS-KEM
- 测量的实现版本：参考实现
- 参数集：`COMPASS-KEM-128`, `COMPASS-KEM-256`, `COMPASS-KEM-384`, `COMPASS-KEM-512`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-11/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `COMPASS-KEM-128` | 指南 | PASS |
| `COMPASS-KEM-256` | 指南 | PASS |
| `COMPASS-KEM-384` | 指南 | PASS |
| `COMPASS-KEM-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `COMPASS-KEM-128` | keygen | 1.61 M | 770 µs | 1.3e+03 | 769 µs | 6265 (5 × 1253) |
| `COMPASS-KEM-128` | enc | 1.64 M | 782 µs | 1.28e+03 | 781 µs | 6210 (5 × 1242) |
| `COMPASS-KEM-128` | dec | 1.66 M | 794 µs | 1.26e+03 | 794 µs | 6220 (5 × 1244) |
| `COMPASS-KEM-256` | keygen | 6.24 M | 2.98 ms | 335 | 2.98 ms | 1660 (5 × 332) |
| `COMPASS-KEM-256` | enc | 6.25 M | 2.99 ms | 335 | 2.99 ms | 1670 (5 × 334) |
| `COMPASS-KEM-256` | dec | 6.30 M | 3.01 ms | 332 | 3.01 ms | 1650 (5 × 330) |
| `COMPASS-KEM-384` | keygen | 3.81 M | 1.82 ms | 550 | 1.82 ms | 2670 (5 × 534) |
| `COMPASS-KEM-384` | enc | 3.97 M | 1.89 ms | 528 | 1.89 ms | 2535 (5 × 507) |
| `COMPASS-KEM-384` | dec | 4.15 M | 1.98 ms | 505 | 1.98 ms | 2520 (5 × 504) |
| `COMPASS-KEM-512` | keygen | 6.63 M | 3.17 ms | 316 | 3.17 ms | 1550 (5 × 310) |
| `COMPASS-KEM-512` | enc | 6.83 M | 3.26 ms | 307 | 3.26 ms | 1530 (5 × 306) |
| `COMPASS-KEM-512` | dec | 7.07 M | 3.38 ms | 296 | 3.38 ms | 1480 (5 × 296) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `COMPASS-KEM-128` | keygen | 26865 | 1692 KiB | 1776 KiB |
| `COMPASS-KEM-128` | enc | 26865 | 1716 KiB | 1784 KiB |
| `COMPASS-KEM-128` | dec | 26865 | 1704 KiB | 1816 KiB |
| `COMPASS-KEM-256` | keygen | 27137 | 1708 KiB | 1820 KiB |
| `COMPASS-KEM-256` | enc | 27137 | 1700 KiB | 1832 KiB |
| `COMPASS-KEM-256` | dec | 27137 | 1716 KiB | 1812 KiB |
| `COMPASS-KEM-384` | keygen | 29121 | 1712 KiB | 1812 KiB |
| `COMPASS-KEM-384` | enc | 29121 | 1728 KiB | 1800 KiB |
| `COMPASS-KEM-384` | dec | 29121 | 1736 KiB | 1808 KiB |
| `COMPASS-KEM-512` | keygen | 29081 | 1700 KiB | 1832 KiB |
| `COMPASS-KEM-512` | enc | 29081 | 1752 KiB | 1820 KiB |
| `COMPASS-KEM-512` | dec | 29081 | 1764 KiB | 1832 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `COMPASS-KEM-128` | 672 | 1504 | 768 | 32 |
| `COMPASS-KEM-256` | 1312 | 2912 | 1472 | 32 |
| `COMPASS-KEM-384` | 2144 | 4704 | 2432 | 32 |
| `COMPASS-KEM-512` | 2848 | 6240 | 3264 | 32 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only** — `shake*` 名称对应 pseudoXOF 的包装函数

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `COMPASS-KEM-128` | keygen | 96% | 0.4% | drng 1, pseudoXOF 6, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-128` | enc | 95% | 0.3% | drng 1, pseudoXOF 6, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-128` | dec | 93% | 0.0% | pseudoXOF 7, pseudohash 1 |
| `COMPASS-KEM-256` | keygen | 97% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-256` | enc | 97% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-256` | dec | 96% | 0.0% | pseudoXOF 21, pseudohash 1 |
| `COMPASS-KEM-384` | keygen | 91% | 0.2% | drng 1, pseudoXOF 12, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-384` | enc | 88% | 0.1% | drng 1, pseudoXOF 12, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-384` | dec | 84% | 0.0% | pseudoXOF 13, pseudohash 1 |
| `COMPASS-KEM-512` | keygen | 93% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-512` | enc | 90% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-512` | dec | 87% | 0.0% | pseudoXOF 21, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `COMPASS-KEM-128` | KAT 日志（sha256 `05aa7e888c5a2bea…`） | `kat/kem-11/COMPASS-KEM-128.log` |
| `COMPASS-KEM-128` | 解封装计时 | `records/kem-11/COMPASS-KEM-128__dec.json` |
| `COMPASS-KEM-128` | 封装计时 | `records/kem-11/COMPASS-KEM-128__enc.json` |
| `COMPASS-KEM-128` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-128__keygen.json` |
| `COMPASS-KEM-128` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-128__dec.json` |
| `COMPASS-KEM-128` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-128__enc.json` |
| `COMPASS-KEM-128` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-128__keygen.json` |
| `COMPASS-KEM-256` | KAT 日志（sha256 `aa4d37b589294bb8…`） | `kat/kem-11/COMPASS-KEM-256.log` |
| `COMPASS-KEM-256` | 解封装计时 | `records/kem-11/COMPASS-KEM-256__dec.json` |
| `COMPASS-KEM-256` | 封装计时 | `records/kem-11/COMPASS-KEM-256__enc.json` |
| `COMPASS-KEM-256` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-256__keygen.json` |
| `COMPASS-KEM-256` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-256__dec.json` |
| `COMPASS-KEM-256` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-256__enc.json` |
| `COMPASS-KEM-256` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-256__keygen.json` |
| `COMPASS-KEM-384` | KAT 日志（sha256 `abd315e709b6f9a0…`） | `kat/kem-11/COMPASS-KEM-384.log` |
| `COMPASS-KEM-384` | 解封装计时 | `records/kem-11/COMPASS-KEM-384__dec.json` |
| `COMPASS-KEM-384` | 封装计时 | `records/kem-11/COMPASS-KEM-384__enc.json` |
| `COMPASS-KEM-384` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-384__keygen.json` |
| `COMPASS-KEM-384` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-384__dec.json` |
| `COMPASS-KEM-384` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-384__enc.json` |
| `COMPASS-KEM-384` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-384__keygen.json` |
| `COMPASS-KEM-512` | KAT 日志（sha256 `42977d1c10a5a3f0…`） | `kat/kem-11/COMPASS-KEM-512.log` |
| `COMPASS-KEM-512` | 解封装计时 | `records/kem-11/COMPASS-KEM-512__dec.json` |
| `COMPASS-KEM-512` | 封装计时 | `records/kem-11/COMPASS-KEM-512__enc.json` |
| `COMPASS-KEM-512` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-512__keygen.json` |
| `COMPASS-KEM-512` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-512__dec.json` |
| `COMPASS-KEM-512` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-512__enc.json` |
| `COMPASS-KEM-512` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
