# kem-28 OAEP-NTRU：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-28` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560871911772160.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：OAEP-NTRU
- 实测实现版本：参考实现
- 参数集：`OAEP-NTRU-648`, `OAEP-NTRU-1296`, `OAEP-NTRU-2592`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | 第 12 代 Intel(R) Core(TM) i7-12700（CPU 2，单核） |
| 时钟 | 最高 2.10 GHz，调频策略为 performance，关闭睿频和 SMT |
| 内存 | 31788 MiB |
| 操作系统 / 内核 | Debian GNU/Linux 13 (trixie) / 6.12.107+deb13-amd64 |
| 编译器 / 构建工具 | gcc (Debian 14.2.0-19) 14.2.0 / cmake 版本 3.31.6 |
| 评测开始 / 结束时间（UTC） | 2026-09-25T10:02:21 / 2026-09-28T10:51:21 |

## 3. 功能测试（KAT）

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-28/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `OAEP-NTRU-648` | 指南 | PASS |
| `OAEP-NTRU-1296` | 指南 | PASS |
| `OAEP-NTRU-2592` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `OAEP-NTRU-648` | 密钥生成 | 179.1 k | 85.6 µs | 1.17e+04 | 85.6 µs | 51885 (5 × 10377) |
| `OAEP-NTRU-648` | 封装 | 124.8 k | 59.6 µs | 1.68e+04 | 59.6 µs | 75045 (5 × 15009) |
| `OAEP-NTRU-648` | 解封装 | 127.9 k | 61.1 µs | 1.64e+04 | 61.1 µs | 72730 (5 × 14546) |
| `OAEP-NTRU-1296` | 密钥生成 | 493.8 k | 236 µs | 4.24e+03 | 236 µs | 19995 (5 × 3999) |
| `OAEP-NTRU-1296` | 封装 | 431.5 k | 206 µs | 4.85e+03 | 206 µs | 23500 (5 × 4700) |
| `OAEP-NTRU-1296` | 解封装 | 339.0 k | 162 µs | 6.17e+03 | 162 µs | 30015 (5 × 6003) |
| `OAEP-NTRU-2592` | 密钥生成 | 1.19 M | 567 µs | 1.76e+03 | 567 µs | 8515 (5 × 1703) |
| `OAEP-NTRU-2592` | 封装 | 1.12 M | 533 µs | 1.88e+03 | 533 µs | 9210 (5 × 1842) |
| `OAEP-NTRU-2592` | 解封装 | 955.5 k | 456 µs | 2.19e+03 | 456 µs | 10880 (5 × 2176) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `OAEP-NTRU-648` | 密钥生成 | 31913 | 1716 KiB | 1784 KiB |
| `OAEP-NTRU-648` | 封装 | 31913 | 1680 KiB | 1804 KiB |
| `OAEP-NTRU-648` | 解封装 | 31913 | 1704 KiB | 1808 KiB |
| `OAEP-NTRU-1296` | 密钥生成 | 31885 | 1720 KiB | 1800 KiB |
| `OAEP-NTRU-1296` | 封装 | 31885 | 1724 KiB | 1820 KiB |
| `OAEP-NTRU-1296` | 解封装 | 31885 | 1716 KiB | 1816 KiB |
| `OAEP-NTRU-2592` | 密钥生成 | 35173 | 1728 KiB | 1836 KiB |
| `OAEP-NTRU-2592` | 封装 | 35173 | 1740 KiB | 1860 KiB |
| `OAEP-NTRU-2592` | 解封装 | 35173 | 1764 KiB | 1840 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `OAEP-NTRU-648` | 1053 | 2138 | 1085 | 32 |
| `OAEP-NTRU-1296` | 2430 | 4924 | 2494 | 32 |
| `OAEP-NTRU-2592` | 4860 | 9848 | 4988 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `OAEP-NTRU-648` | 密钥生成 | 13% | 13% | drng 2, sm3hash 1 |
| `OAEP-NTRU-648` | 封装 | 52% | 10% | drng 1, pseudoXOF 2, sm3hash 1 |
| `OAEP-NTRU-648` | 解封装 | 33% | 0.0% | pseudoXOF 2 |
| `OAEP-NTRU-1296` | 密钥生成 | 23% | 7.9% | drng 2, pseudohash 1 |
| `OAEP-NTRU-1296` | 封装 | 59% | 4.5% | drng 1, pseudoXOF 2, pseudohash 1 |
| `OAEP-NTRU-1296` | 解封装 | 42% | 0.0% | pseudoXOF 2 |
| `OAEP-NTRU-2592` | 密钥生成 | 20% | 5.7% | drng 2, pseudohash 1 |
| `OAEP-NTRU-2592` | 封装 | 66% | 3.1% | drng 1, pseudoXOF 2, pseudohash 1 |
| `OAEP-NTRU-2592` | 解封装 | 53% | 0.0% | pseudoXOF 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `OAEP-NTRU-648` | KAT 日志（sha256 `886ccac7024b239f…`） | `kat/kem-28/OAEP-NTRU-648.log` |
| `OAEP-NTRU-648` | 解封装计时 | `records/kem-28/OAEP-NTRU-648__dec.json` |
| `OAEP-NTRU-648` | 封装计时 | `records/kem-28/OAEP-NTRU-648__enc.json` |
| `OAEP-NTRU-648` | 密钥生成计时 | `records/kem-28/OAEP-NTRU-648__keygen.json` |
| `OAEP-NTRU-648` | 解封装哈希剖析 | `profile/kem-28/OAEP-NTRU-648__dec.json` |
| `OAEP-NTRU-648` | 封装哈希剖析 | `profile/kem-28/OAEP-NTRU-648__enc.json` |
| `OAEP-NTRU-648` | 密钥生成哈希剖析 | `profile/kem-28/OAEP-NTRU-648__keygen.json` |
| `OAEP-NTRU-1296` | KAT 日志（sha256 `cd9f7c70eb0e9a17…`） | `kat/kem-28/OAEP-NTRU-1296.log` |
| `OAEP-NTRU-1296` | 解封装计时 | `records/kem-28/OAEP-NTRU-1296__dec.json` |
| `OAEP-NTRU-1296` | 封装计时 | `records/kem-28/OAEP-NTRU-1296__enc.json` |
| `OAEP-NTRU-1296` | 密钥生成计时 | `records/kem-28/OAEP-NTRU-1296__keygen.json` |
| `OAEP-NTRU-1296` | 解封装哈希剖析 | `profile/kem-28/OAEP-NTRU-1296__dec.json` |
| `OAEP-NTRU-1296` | 封装哈希剖析 | `profile/kem-28/OAEP-NTRU-1296__enc.json` |
| `OAEP-NTRU-1296` | 密钥生成哈希剖析 | `profile/kem-28/OAEP-NTRU-1296__keygen.json` |
| `OAEP-NTRU-2592` | KAT 日志（sha256 `fd28bf1da00f1daf…`） | `kat/kem-28/OAEP-NTRU-2592.log` |
| `OAEP-NTRU-2592` | 解封装计时 | `records/kem-28/OAEP-NTRU-2592__dec.json` |
| `OAEP-NTRU-2592` | 封装计时 | `records/kem-28/OAEP-NTRU-2592__enc.json` |
| `OAEP-NTRU-2592` | 密钥生成计时 | `records/kem-28/OAEP-NTRU-2592__keygen.json` |
| `OAEP-NTRU-2592` | 解封装哈希剖析 | `profile/kem-28/OAEP-NTRU-2592__dec.json` |
| `OAEP-NTRU-2592` | 封装哈希剖析 | `profile/kem-28/OAEP-NTRU-2592__enc.json` |
| `OAEP-NTRU-2592` | 密钥生成哈希剖析 | `profile/kem-28/OAEP-NTRU-2592__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
