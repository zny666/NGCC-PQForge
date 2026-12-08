# kem-31 QIMEN-PIKE：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-31` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560872306036736.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：QIMEN-PIKE
- 测量的实现版本：参考实现
- 参数集：`NGCC-1`, `NGCC-2`, `NGCC-3`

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

计时前，每个库均与提交的 KAT 向量进行核对（测试框架中的 SHA-256 清单为 `kem-31/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `NGCC-1` | harness-default | PASS |
| `NGCC-2` | harness-default | PASS |
| `NGCC-3` | harness-default | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `NGCC-1` | keygen | 391.07 M | 187 ms | 5.34 | 187 ms | 100 (5 × 20) |
| `NGCC-1` | enc | 129.56 M | 61.9 ms | 16.2 | 61.9 ms | 100 (5 × 20) |
| `NGCC-1` | dec | 200.66 M | 96.1 ms | 10.4 | 96.1 ms | 100 (5 × 20) |
| `NGCC-2` | keygen | 1.28 G | 617 ms | 1.62 | 614 ms | 100 (5 × 20) |
| `NGCC-2` | enc | 409.71 M | 197 ms | 5.07 | 196 ms | 100 (5 × 20) |
| `NGCC-2` | dec | 638.67 M | 306 ms | 3.27 | 306 ms | 100 (5 × 20) |
| `NGCC-3` | keygen | 8.51 G | 4.09 s | 0.244 | 4.09 s | 100 (5 × 20) |
| `NGCC-3` | enc | 3.13 G | 1.5 s | 0.666 | 1.5 s | 100 (5 × 20) |
| `NGCC-3` | dec | 4.79 G | 2.3 s | 0.435 | 2.3 s | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `NGCC-1` | keygen | 406725 | 1964 KiB | 33016 KiB |
| `NGCC-1` | enc | 406725 | 4148 KiB | 4212 KiB |
| `NGCC-1` | dec | 406725 | 4888 KiB | 20116 KiB |
| `NGCC-2` | keygen | 521193 | 1972 KiB | 82072 KiB |
| `NGCC-2` | enc | 521193 | 6648 KiB | 6712 KiB |
| `NGCC-2` | dec | 521193 | 8584 KiB | 48224 KiB |
| `NGCC-3` | keygen | 1018501 | 2004 KiB | 319592 KiB |
| `NGCC-3` | enc | 1018501 | 20100 KiB | 20180 KiB |
| `NGCC-3` | dec | 1018501 | 27632 KiB | 184904 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 数值。存在差异时，参见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `NGCC-1` | 389 | 472 | 602 | 32 |
| `NGCC-2` | 592 | 734 | 882 | 32 |
| `NGCC-3` | 1198 | 1497 | 1746 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**bypass** — G、KDF 和流生成使用自带 SM3 + 计数器 XOF（pike_hash.c）；仅随机性使用 DRNG

各操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，通过链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作调用次数 |
|---|---|---|---|---|
| `NGCC-1` | keygen | 0.0% | 2.1% | drng 1.88e+03 |
| `NGCC-1` | enc | 0.0% | 0.0% | drng 1 |
| `NGCC-1` | dec | 0.0% | 0.0% | – |
| `NGCC-2` | keygen | 0.0% | 0.4% | drng 1.03e+03 |
| `NGCC-2` | enc | 0.0% | 0.0% | drng 1 |
| `NGCC-2` | dec | 0.0% | 0.0% | – |
| `NGCC-3` | keygen | 0.0% | 0.1% | drng 1.18e+03 |
| `NGCC-3` | enc | 0.0% | 0.0% | drng 1 |
| `NGCC-3` | dec | 0.0% | 0.0% | – |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `NGCC-1` | KAT 日志（sha256 `2c845310e7156118…`） | `kat/kem-31/NGCC-1.log` |
| `NGCC-1` | 解封装计时 | `records/kem-31/NGCC-1__dec.json` |
| `NGCC-1` | 封装计时 | `records/kem-31/NGCC-1__enc.json` |
| `NGCC-1` | 密钥生成计时 | `records/kem-31/NGCC-1__keygen.json` |
| `NGCC-1` | 解封装哈希剖析 | `profile/kem-31/NGCC-1__dec.json` |
| `NGCC-1` | 封装哈希剖析 | `profile/kem-31/NGCC-1__enc.json` |
| `NGCC-1` | 密钥生成哈希剖析 | `profile/kem-31/NGCC-1__keygen.json` |
| `NGCC-2` | KAT 日志（sha256 `140cf05be0fb553b…`） | `kat/kem-31/NGCC-2.log` |
| `NGCC-2` | 解封装计时 | `records/kem-31/NGCC-2__dec.json` |
| `NGCC-2` | 封装计时 | `records/kem-31/NGCC-2__enc.json` |
| `NGCC-2` | 密钥生成计时 | `records/kem-31/NGCC-2__keygen.json` |
| `NGCC-2` | 解封装哈希剖析 | `profile/kem-31/NGCC-2__dec.json` |
| `NGCC-2` | 封装哈希剖析 | `profile/kem-31/NGCC-2__enc.json` |
| `NGCC-2` | 密钥生成哈希剖析 | `profile/kem-31/NGCC-2__keygen.json` |
| `NGCC-3` | KAT 日志（sha256 `f903879c280b0b43…`） | `kat/kem-31/NGCC-3.log` |
| `NGCC-3` | 解封装计时 | `records/kem-31/NGCC-3__dec.json` |
| `NGCC-3` | 封装计时 | `records/kem-31/NGCC-3__enc.json` |
| `NGCC-3` | 密钥生成计时 | `records/kem-31/NGCC-3__keygen.json` |
| `NGCC-3` | 解封装哈希剖析 | `profile/kem-31/NGCC-3__dec.json` |
| `NGCC-3` | 封装哈希剖析 | `profile/kem-31/NGCC-3__enc.json` |
| `NGCC-3` | 密钥生成哈希剖析 | `profile/kem-31/NGCC-3__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
