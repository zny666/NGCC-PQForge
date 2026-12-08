# kem-07 BRQC：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-07` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843751215104.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BRQC
- 实测实现版本：参考实现
- 参数集：`BRQC-128`, `BRQC-256`, `BRQC-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-07/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BRQC-128` | 指南 | PASS |
| `BRQC-256` | 指南 | PASS |
| `BRQC-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BRQC-128` | 密钥生成 | 3.03 M | 1.45 ms | 690 | 1.45 ms | 3365 (5 × 673) |
| `BRQC-128` | 封装 | 6.65 M | 3.17 ms | 315 | 3.17 ms | 1565 (5 × 313) |
| `BRQC-128` | 解封装 | 94.14 M | 45 ms | 22.2 | 45 ms | 115 (5 × 23) |
| `BRQC-256` | 密钥生成 | 9.07 M | 4.33 ms | 231 | 4.33 ms | 1225 (5 × 245) |
| `BRQC-256` | 封装 | 18.72 M | 8.94 ms | 112 | 8.93 ms | 580 (5 × 116) |
| `BRQC-256` | 解封装 | 256.46 M | 122 ms | 8.16 | 123 ms | 100 (5 × 20) |
| `BRQC-512` | 密钥生成 | 26.53 M | 12.7 ms | 78.9 | 12.7 ms | 410 (5 × 82) |
| `BRQC-512` | 封装 | 55.45 M | 26.5 ms | 37.8 | 26.5 ms | 190 (5 × 38) |
| `BRQC-512` | 解封装 | 1.07 G | 510 ms | 1.96 | 510 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BRQC-128` | 密钥生成 | 137057 | 1796 KiB | 1920 KiB |
| `BRQC-128` | 封装 | 137057 | 1856 KiB | 1928 KiB |
| `BRQC-128` | 解封装 | 137057 | 1860 KiB | 1932 KiB |
| `BRQC-256` | 密钥生成 | 137913 | 1800 KiB | 1936 KiB |
| `BRQC-256` | 封装 | 137913 | 1884 KiB | 1988 KiB |
| `BRQC-256` | 解封装 | 137913 | 1916 KiB | 1996 KiB |
| `BRQC-512` | 密钥生成 | 138001 | 1828 KiB | 1988 KiB |
| `BRQC-512` | 封装 | 138001 | 2000 KiB | 2072 KiB |
| `BRQC-512` | 解封装 | 138001 | 2056 KiB | 2128 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BRQC-128` | 1954 | 2066 | 3844 | 64 |
| `BRQC-256` | 3345 | 3471 | 6626 | 64 |
| `BRQC-512` | 6562 | 6712 | 13060 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；G/H 使用 pseudohash；种子展开通过每个种子独立的 ICCS DRNG 实例；XKCP Keccak 不可达

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BRQC-128` | 密钥生成 | 0.0% | 7.7% | drng 10 |
| `BRQC-128` | 封装 | 5.3% | 3.7% | drng 11, pseudohash 2 |
| `BRQC-128` | 解封装 | 0.4% | 0.6% | drng 17, pseudohash 2 |
| `BRQC-256` | 密钥生成 | 0.0% | 4.7% | drng 10.6 |
| `BRQC-256` | 封装 | 3.1% | 2.1% | drng 11.3, pseudohash 2 |
| `BRQC-256` | 解封装 | 0.2% | 0.4% | drng 18, pseudohash 2 |
| `BRQC-512` | 密钥生成 | 0.0% | 2.9% | drng 10.3 |
| `BRQC-512` | 封装 | 2.1% | 1.3% | drng 11, pseudohash 2 |
| `BRQC-512` | 解封装 | 0.1% | 0.2% | drng 17, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BRQC-128` | KAT 日志（sha256 `6d0ab26eb7ee280a…`） | `kat/kem-07/BRQC-128.log` |
| `BRQC-128` | 解封装计时 | `records/kem-07/BRQC-128__dec.json` |
| `BRQC-128` | 封装计时 | `records/kem-07/BRQC-128__enc.json` |
| `BRQC-128` | 密钥生成计时 | `records/kem-07/BRQC-128__keygen.json` |
| `BRQC-128` | 解封装哈希剖析 | `profile/kem-07/BRQC-128__dec.json` |
| `BRQC-128` | 封装哈希剖析 | `profile/kem-07/BRQC-128__enc.json` |
| `BRQC-128` | 密钥生成哈希剖析 | `profile/kem-07/BRQC-128__keygen.json` |
| `BRQC-256` | KAT 日志（sha256 `401006efa186c1d1…`） | `kat/kem-07/BRQC-256.log` |
| `BRQC-256` | 解封装计时 | `records/kem-07/BRQC-256__dec.json` |
| `BRQC-256` | 封装计时 | `records/kem-07/BRQC-256__enc.json` |
| `BRQC-256` | 密钥生成计时 | `records/kem-07/BRQC-256__keygen.json` |
| `BRQC-256` | 解封装哈希剖析 | `profile/kem-07/BRQC-256__dec.json` |
| `BRQC-256` | 封装哈希剖析 | `profile/kem-07/BRQC-256__enc.json` |
| `BRQC-256` | 密钥生成哈希剖析 | `profile/kem-07/BRQC-256__keygen.json` |
| `BRQC-512` | KAT 日志（sha256 `55c93e9132eca886…`） | `kat/kem-07/BRQC-512.log` |
| `BRQC-512` | 解封装计时 | `records/kem-07/BRQC-512__dec.json` |
| `BRQC-512` | 封装计时 | `records/kem-07/BRQC-512__enc.json` |
| `BRQC-512` | 密钥生成计时 | `records/kem-07/BRQC-512__keygen.json` |
| `BRQC-512` | 解封装哈希剖析 | `profile/kem-07/BRQC-512__dec.json` |
| `BRQC-512` | 封装哈希剖析 | `profile/kem-07/BRQC-512__enc.json` |
| `BRQC-512` | 密钥生成哈希剖析 | `profile/kem-07/BRQC-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
