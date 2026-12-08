# kem-11 COMPASS-KEM：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `kem-11` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844283891712.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行独立测量。本报告并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：COMPASS-KEM
- 测量的实现版本：参考实现
- 参数集：`COMPASS-KEM-128`, `COMPASS-KEM-256`, `COMPASS-KEM-384`, `COMPASS-KEM-512`

## 2. 评测环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 频率 | 固定 2.71 GHz（调速器为 performance，最低 = 最高），关闭 boost，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量活动开始 / 结束（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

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
| `COMPASS-KEM-128` | keygen | 1.51 M | 561 µs | 1.78e+03 | 561 µs | 5455 (5 × 1091) |
| `COMPASS-KEM-128` | enc | 1.53 M | 568 µs | 1.76e+03 | 569 µs | 5495 (5 × 1099) |
| `COMPASS-KEM-128` | dec | 1.55 M | 577 µs | 1.73e+03 | 577 µs | 5395 (5 × 1079) |
| `COMPASS-KEM-256` | keygen | 5.88 M | 2.18 ms | 459 | 2.18 ms | 1420 (5 × 284) |
| `COMPASS-KEM-256` | enc | 5.90 M | 2.19 ms | 457 | 2.19 ms | 1445 (5 × 289) |
| `COMPASS-KEM-256` | dec | 5.94 M | 2.2 ms | 454 | 2.2 ms | 1435 (5 × 287) |
| `COMPASS-KEM-384` | keygen | 3.53 M | 1.31 ms | 763 | 1.31 ms | 2315 (5 × 463) |
| `COMPASS-KEM-384` | enc | 3.67 M | 1.36 ms | 735 | 1.35 ms | 2325 (5 × 465) |
| `COMPASS-KEM-384` | dec | 3.75 M | 1.39 ms | 719 | 1.39 ms | 2140 (5 × 428) |
| `COMPASS-KEM-512` | keygen | 6.21 M | 2.3 ms | 434 | 2.29 ms | 1365 (5 × 273) |
| `COMPASS-KEM-512` | enc | 6.37 M | 2.36 ms | 423 | 2.34 ms | 1275 (5 × 255) |
| `COMPASS-KEM-512` | dec | 6.46 M | 2.4 ms | 418 | 2.4 ms | 1315 (5 × 263) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存取进程内存使用的高水位（VmHWM），其中包含基准驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法独占内存。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `COMPASS-KEM-128` | keygen | 24544 | 1416 KiB | 1496 KiB |
| `COMPASS-KEM-128` | enc | 24544 | 1432 KiB | 1500 KiB |
| `COMPASS-KEM-128` | dec | 24544 | 1432 KiB | 1500 KiB |
| `COMPASS-KEM-256` | keygen | 24976 | 1420 KiB | 1508 KiB |
| `COMPASS-KEM-256` | enc | 24976 | 1444 KiB | 1512 KiB |
| `COMPASS-KEM-256` | dec | 24976 | 1444 KiB | 1512 KiB |
| `COMPASS-KEM-384` | keygen | 26128 | 1424 KiB | 1516 KiB |
| `COMPASS-KEM-384` | enc | 26128 | 1448 KiB | 1520 KiB |
| `COMPASS-KEM-384` | dec | 26128 | 1452 KiB | 1524 KiB |
| `COMPASS-KEM-512` | keygen | 26208 | 1428 KiB | 1536 KiB |
| `COMPASS-KEM-512` | enc | 26208 | 3500 KiB | 3564 KiB |
| `COMPASS-KEM-512` | dec | 26208 | 1472 KiB | 1544 KiB |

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
| `COMPASS-KEM-128` | keygen | 97% | 0.4% | drng 1, pseudoXOF 6, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-128` | enc | 96% | 0.3% | drng 1, pseudoXOF 6, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-128` | dec | 94% | 0.0% | pseudoXOF 7, pseudohash 1 |
| `COMPASS-KEM-256` | keygen | 98% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-256` | enc | 97% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-256` | dec | 97% | 0.0% | pseudoXOF 21, pseudohash 1 |
| `COMPASS-KEM-384` | keygen | 93% | 0.2% | drng 1, pseudoXOF 12, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-384` | enc | 91% | 0.1% | drng 1, pseudoXOF 12, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-384` | dec | 88% | 0.0% | pseudoXOF 13, pseudohash 1 |
| `COMPASS-KEM-512` | keygen | 94% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-512` | enc | 93% | 0.1% | drng 1, pseudoXOF 20, pseudohash 1, sm3hash 1 |
| `COMPASS-KEM-512` | dec | 91% | 0.0% | pseudoXOF 21, pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录对应的命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `COMPASS-KEM-128` | KAT 日志（sha256 `dbc283a62e47ee76…`） | `kat/kem-11/COMPASS-KEM-128.log` |
| `COMPASS-KEM-128` | 解封装计时 | `records/kem-11/COMPASS-KEM-128__dec.json` |
| `COMPASS-KEM-128` | 封装计时 | `records/kem-11/COMPASS-KEM-128__enc.json` |
| `COMPASS-KEM-128` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-128__keygen.json` |
| `COMPASS-KEM-128` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-128__dec.json` |
| `COMPASS-KEM-128` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-128__enc.json` |
| `COMPASS-KEM-128` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-128__keygen.json` |
| `COMPASS-KEM-256` | KAT 日志（sha256 `c52543665853268a…`） | `kat/kem-11/COMPASS-KEM-256.log` |
| `COMPASS-KEM-256` | 解封装计时 | `records/kem-11/COMPASS-KEM-256__dec.json` |
| `COMPASS-KEM-256` | 封装计时 | `records/kem-11/COMPASS-KEM-256__enc.json` |
| `COMPASS-KEM-256` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-256__keygen.json` |
| `COMPASS-KEM-256` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-256__dec.json` |
| `COMPASS-KEM-256` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-256__enc.json` |
| `COMPASS-KEM-256` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-256__keygen.json` |
| `COMPASS-KEM-384` | KAT 日志（sha256 `b9a5b47f1a5c37f2…`） | `kat/kem-11/COMPASS-KEM-384.log` |
| `COMPASS-KEM-384` | 解封装计时 | `records/kem-11/COMPASS-KEM-384__dec.json` |
| `COMPASS-KEM-384` | 封装计时 | `records/kem-11/COMPASS-KEM-384__enc.json` |
| `COMPASS-KEM-384` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-384__keygen.json` |
| `COMPASS-KEM-384` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-384__dec.json` |
| `COMPASS-KEM-384` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-384__enc.json` |
| `COMPASS-KEM-384` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-384__keygen.json` |
| `COMPASS-KEM-512` | KAT 日志（sha256 `eb46faa326ec90ae…`） | `kat/kem-11/COMPASS-KEM-512.log` |
| `COMPASS-KEM-512` | 解封装计时 | `records/kem-11/COMPASS-KEM-512__dec.json` |
| `COMPASS-KEM-512` | 封装计时 | `records/kem-11/COMPASS-KEM-512__enc.json` |
| `COMPASS-KEM-512` | 密钥生成计时 | `records/kem-11/COMPASS-KEM-512__keygen.json` |
| `COMPASS-KEM-512` | 解封装哈希剖析 | `profile/kem-11/COMPASS-KEM-512__dec.json` |
| `COMPASS-KEM-512` | 封装哈希剖析 | `profile/kem-11/COMPASS-KEM-512__enc.json` |
| `COMPASS-KEM-512` | 密钥生成哈希剖析 | `profile/kem-11/COMPASS-KEM-512__keygen.json` |

脚本：位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
