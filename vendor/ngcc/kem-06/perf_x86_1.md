# kem-06 BRA：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-06` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843625385984.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：BRA
- 实测实现版本：参考实现
- 参数集：`BRA-128`, `BRA-256`, `BRA-512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-06/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `BRA-128` | 指南 | PASS |
| `BRA-256` | 指南 | PASS |
| `BRA-512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `BRA-128` | 密钥生成 | 2.04 M | 976 µs | 1.02e+03 | 976 µs | 4890 (5 × 978) |
| `BRA-128` | 封装 | 4.52 M | 2.16 ms | 463 | 2.16 ms | 2295 (5 × 459) |
| `BRA-128` | 解封装 | 50.59 M | 24.2 ms | 41.4 | 24.2 ms | 210 (5 × 42) |
| `BRA-256` | 密钥生成 | 4.37 M | 2.09 ms | 479 | 2.09 ms | 2345 (5 × 469) |
| `BRA-256` | 封装 | 9.38 M | 4.48 ms | 223 | 4.48 ms | 1110 (5 × 222) |
| `BRA-256` | 解封装 | 102.18 M | 48.8 ms | 20.5 | 48.8 ms | 105 (5 × 21) |
| `BRA-512` | 密钥生成 | 8.37 M | 4 ms | 250 | 4 ms | 1235 (5 × 247) |
| `BRA-512` | 封装 | 18.55 M | 8.86 ms | 113 | 8.86 ms | 565 (5 × 113) |
| `BRA-512` | 解封装 | 262.02 M | 125 ms | 7.99 | 125 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `BRA-128` | 密钥生成 | 137009 | 1808 KiB | 1904 KiB |
| `BRA-128` | 封装 | 137009 | 1828 KiB | 1940 KiB |
| `BRA-128` | 解封装 | 137009 | 1844 KiB | 1944 KiB |
| `BRA-256` | 密钥生成 | 137105 | 1808 KiB | 1928 KiB |
| `BRA-256` | 封装 | 137105 | 1852 KiB | 1924 KiB |
| `BRA-256` | 解封装 | 137105 | 1868 KiB | 1980 KiB |
| `BRA-512` | 密钥生成 | 137177 | 1796 KiB | 1948 KiB |
| `BRA-512` | 封装 | 137177 | 1908 KiB | 1980 KiB |
| `BRA-512` | 解封装 | 137177 | 1928 KiB | 2004 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `BRA-128` | 1078 | 1176 | 2092 | 64 |
| `BRA-256` | 1735 | 1841 | 3406 | 64 |
| `BRA-512` | 3573 | 3717 | 7082 | 64 |

## 对称密码原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**；G/H 使用 pseudohash；种子展开通过每个种子独立的 ICCS DRNG 实例；XKCP Keccak 不可达

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `BRA-128` | 密钥生成 | 0.0% | 7.7% | drng 10 |
| `BRA-128` | 封装 | 4.5% | 3.8% | drng 11, pseudohash 2 |
| `BRA-128` | 解封装 | 0.4% | 0.7% | drng 17, pseudohash 2 |
| `BRA-256` | 密钥生成 | 0.0% | 5.2% | drng 10.3 |
| `BRA-256` | 封装 | 3.4% | 2.6% | drng 11.4, pseudohash 2 |
| `BRA-256` | 解封装 | 0.3% | 0.5% | drng 18, pseudohash 2 |
| `BRA-512` | 密钥生成 | 0.0% | 4.7% | drng 10 |
| `BRA-512` | 封装 | 3.4% | 2.3% | drng 11, pseudohash 2 |
| `BRA-512` | 解封装 | 0.2% | 0.4% | drng 17, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `BRA-128` | KAT 日志（sha256 `83cfcc4b15427a33…`） | `kat/kem-06/BRA-128.log` |
| `BRA-128` | 解封装计时 | `records/kem-06/BRA-128__dec.json` |
| `BRA-128` | 封装计时 | `records/kem-06/BRA-128__enc.json` |
| `BRA-128` | 密钥生成计时 | `records/kem-06/BRA-128__keygen.json` |
| `BRA-128` | 解封装哈希剖析 | `profile/kem-06/BRA-128__dec.json` |
| `BRA-128` | 封装哈希剖析 | `profile/kem-06/BRA-128__enc.json` |
| `BRA-128` | 密钥生成哈希剖析 | `profile/kem-06/BRA-128__keygen.json` |
| `BRA-256` | KAT 日志（sha256 `ae1bdf0662bc64c2…`） | `kat/kem-06/BRA-256.log` |
| `BRA-256` | 解封装计时 | `records/kem-06/BRA-256__dec.json` |
| `BRA-256` | 封装计时 | `records/kem-06/BRA-256__enc.json` |
| `BRA-256` | 密钥生成计时 | `records/kem-06/BRA-256__keygen.json` |
| `BRA-256` | 解封装哈希剖析 | `profile/kem-06/BRA-256__dec.json` |
| `BRA-256` | 封装哈希剖析 | `profile/kem-06/BRA-256__enc.json` |
| `BRA-256` | 密钥生成哈希剖析 | `profile/kem-06/BRA-256__keygen.json` |
| `BRA-512` | KAT 日志（sha256 `23c014a046ebea39…`） | `kat/kem-06/BRA-512.log` |
| `BRA-512` | 解封装计时 | `records/kem-06/BRA-512__dec.json` |
| `BRA-512` | 封装计时 | `records/kem-06/BRA-512__enc.json` |
| `BRA-512` | 密钥生成计时 | `records/kem-06/BRA-512__keygen.json` |
| `BRA-512` | 解封装哈希剖析 | `profile/kem-06/BRA-512__dec.json` |
| `BRA-512` | 封装哈希剖析 | `profile/kem-06/BRA-512__enc.json` |
| `BRA-512` | 密钥生成哈希剖析 | `profile/kem-06/BRA-512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
