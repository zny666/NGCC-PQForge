# kem-01 Aigis-Enc+：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-01` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560842975268864.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Aigis-Enc+
- 实测实现版本：参考实现
- 参数集：`Aigis-enc1`, `Aigis-enc2`, `Aigis-enc3`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-01/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Aigis-enc1` | 指南 | PASS |
| `Aigis-enc2` | 指南 | PASS |
| `Aigis-enc3` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Aigis-enc1` | 密钥生成 | 269.2 k | 129 µs | 7.78e+03 | 129 µs | 35300 (5 × 7060) |
| `Aigis-enc1` | 封装 | 331.4 k | 158 µs | 6.32e+03 | 158 µs | 30135 (5 × 6027) |
| `Aigis-enc1` | 解封装 | 373.2 k | 178 µs | 5.61e+03 | 178 µs | 26820 (5 × 5364) |
| `Aigis-enc2` | 密钥生成 | 448.1 k | 214 µs | 4.67e+03 | 214 µs | 21835 (5 × 4367) |
| `Aigis-enc2` | 封装 | 602.4 k | 288 µs | 3.47e+03 | 288 µs | 16975 (5 × 3395) |
| `Aigis-enc2` | 解封装 | 705.1 k | 337 µs | 2.97e+03 | 337 µs | 14445 (5 × 2889) |
| `Aigis-enc3` | 密钥生成 | 1.01 M | 482 µs | 2.08e+03 | 482 µs | 9835 (5 × 1967) |
| `Aigis-enc3` | 封装 | 1.35 M | 644 µs | 1.55e+03 | 644 µs | 7565 (5 × 1513) |
| `Aigis-enc3` | 解封装 | 1.61 M | 770 µs | 1.3e+03 | 770 µs | 6380 (5 × 1276) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Aigis-enc1` | 密钥生成 | 40689 | 1720 KiB | 1792 KiB |
| `Aigis-enc1` | 封装 | 40689 | 1680 KiB | 1808 KiB |
| `Aigis-enc1` | 解封装 | 40689 | 1728 KiB | 1820 KiB |
| `Aigis-enc2` | 密钥生成 | 45033 | 1720 KiB | 1828 KiB |
| `Aigis-enc2` | 封装 | 45033 | 1748 KiB | 1812 KiB |
| `Aigis-enc2` | 解封装 | 45033 | 1732 KiB | 1836 KiB |
| `Aigis-enc3` | 密钥生成 | 51537 | 1720 KiB | 1844 KiB |
| `Aigis-enc3` | 封装 | 51537 | 1768 KiB | 1840 KiB |
| `Aigis-enc3` | 解封装 | 51537 | 1788 KiB | 1872 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Aigis-enc1` | 656 | 1456 | 896 | 16 |
| `Aigis-enc2` | 1312 | 2912 | 1664 | 32 |
| `Aigis-enc3` | 2624 | 5824 | 3584 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**，自带 fips202.c 已编译，但 API 无法到达该代码

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `Aigis-enc1` | 密钥生成 | 30% | 37% | drng 15, pseudoXOF 3, sm3hash 1 |
| `Aigis-enc1` | 封装 | 35% | 28% | drng 13, pseudoXOF 4, sm3hash 1 |
| `Aigis-enc1` | 解封装 | 33% | 23% | drng 12, pseudoXOF 4, sm3hash 1 |
| `Aigis-enc2` | 密钥生成 | 30% | 36% | drng 23, pseudoXOF 2, pseudohash 1, sm3hash 1 |
| `Aigis-enc2` | 封装 | 35% | 26% | drng 21, pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `Aigis-enc2` | 解封装 | 31% | 21% | drng 20, pseudoXOF 4, pseudohash 1 |
| `Aigis-enc3` | 密钥生成 | 38% | 31% | drng 42.8, pseudoXOF 2, pseudohash 2 |
| `Aigis-enc3` | 封装 | 39% | 23% | drng 41, pseudoXOF 3, pseudohash 2 |
| `Aigis-enc3` | 解封装 | 35% | 19% | drng 40, pseudoXOF 4, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Aigis-enc1` | KAT 日志（sha256 `b11498bb40d35ef1…`） | `kat/kem-01/Aigis-enc1.log` |
| `Aigis-enc1` | 解封装计时 | `records/kem-01/Aigis-enc1__dec.json` |
| `Aigis-enc1` | 封装计时 | `records/kem-01/Aigis-enc1__enc.json` |
| `Aigis-enc1` | 密钥生成计时 | `records/kem-01/Aigis-enc1__keygen.json` |
| `Aigis-enc1` | 解封装哈希剖析 | `profile/kem-01/Aigis-enc1__dec.json` |
| `Aigis-enc1` | 封装哈希剖析 | `profile/kem-01/Aigis-enc1__enc.json` |
| `Aigis-enc1` | 密钥生成哈希剖析 | `profile/kem-01/Aigis-enc1__keygen.json` |
| `Aigis-enc2` | KAT 日志（sha256 `0e34c80db17af3ba…`） | `kat/kem-01/Aigis-enc2.log` |
| `Aigis-enc2` | 解封装计时 | `records/kem-01/Aigis-enc2__dec.json` |
| `Aigis-enc2` | 封装计时 | `records/kem-01/Aigis-enc2__enc.json` |
| `Aigis-enc2` | 密钥生成计时 | `records/kem-01/Aigis-enc2__keygen.json` |
| `Aigis-enc2` | 解封装哈希剖析 | `profile/kem-01/Aigis-enc2__dec.json` |
| `Aigis-enc2` | 封装哈希剖析 | `profile/kem-01/Aigis-enc2__enc.json` |
| `Aigis-enc2` | 密钥生成哈希剖析 | `profile/kem-01/Aigis-enc2__keygen.json` |
| `Aigis-enc3` | KAT 日志（sha256 `576d178dade126a3…`） | `kat/kem-01/Aigis-enc3.log` |
| `Aigis-enc3` | 解封装计时 | `records/kem-01/Aigis-enc3__dec.json` |
| `Aigis-enc3` | 封装计时 | `records/kem-01/Aigis-enc3__enc.json` |
| `Aigis-enc3` | 密钥生成计时 | `records/kem-01/Aigis-enc3__keygen.json` |
| `Aigis-enc3` | 解封装哈希剖析 | `profile/kem-01/Aigis-enc3__dec.json` |
| `Aigis-enc3` | 封装哈希剖析 | `profile/kem-01/Aigis-enc3__enc.json` |
| `Aigis-enc3` | 密钥生成哈希剖析 | `profile/kem-01/Aigis-enc3__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
