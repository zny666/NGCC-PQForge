# kem-15 FLIT：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-15` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560844812374016.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：FLIT
- 实测实现版本：参考实现
- 参数集：`FLIT128_REF`, `FLIT256_REF`, `FLIT512_REF`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-15/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `FLIT128_REF` | 指南 | PASS |
| `FLIT256_REF` | 指南 | PASS |
| `FLIT512_REF` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `FLIT128_REF` | 密钥生成 | 140.0 k | 66.9 µs | 1.49e+04 | 66.9 µs | 69615 (5 × 13923) |
| `FLIT128_REF` | 封装 | 121.3 k | 57.9 µs | 1.73e+04 | 57.9 µs | 76440 (5 × 15288) |
| `FLIT128_REF` | 解封装 | 156.9 k | 75 µs | 1.33e+04 | 74.9 µs | 59630 (5 × 11926) |
| `FLIT256_REF` | 密钥生成 | 348.2 k | 166 µs | 6.01e+03 | 166 µs | 30815 (5 × 6163) |
| `FLIT256_REF` | 封装 | 255.5 k | 122 µs | 8.19e+03 | 122 µs | 38830 (5 × 7766) |
| `FLIT256_REF` | 解封装 | 362.5 k | 173 µs | 5.77e+03 | 173 µs | 27475 (5 × 5495) |
| `FLIT512_REF` | 密钥生成 | 1.41 M | 674 µs | 1.48e+03 | 674 µs | 6540 (5 × 1308) |
| `FLIT512_REF` | 封装 | 943.2 k | 451 µs | 2.22e+03 | 450 µs | 10400 (5 × 2080) |
| `FLIT512_REF` | 解封装 | 1.26 M | 602 µs | 1.66e+03 | 602 µs | 7995 (5 × 1599) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `FLIT128_REF` | 密钥生成 | 31873 | 1684 KiB | 1800 KiB |
| `FLIT128_REF` | 封装 | 31873 | 1656 KiB | 1784 KiB |
| `FLIT128_REF` | 解封装 | 31873 | 1716 KiB | 1780 KiB |
| `FLIT256_REF` | 密钥生成 | 32321 | 1684 KiB | 1804 KiB |
| `FLIT256_REF` | 封装 | 32321 | 1720 KiB | 1816 KiB |
| `FLIT256_REF` | 解封装 | 32321 | 1720 KiB | 1808 KiB |
| `FLIT512_REF` | 密钥生成 | 31745 | 1724 KiB | 1832 KiB |
| `FLIT512_REF` | 封装 | 31745 | 1740 KiB | 1824 KiB |
| `FLIT512_REF` | 解封装 | 31745 | 1736 KiB | 1804 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `FLIT128_REF` | 615 | 1351 | 512 | 32 |
| `FLIT256_REF` | 1229 | 2605 | 1024 | 32 |
| `FLIT512_REF` | 3072 | 6336 | 2304 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `FLIT128_REF` | 密钥生成 | 31% | 6.6% | drng 2, pseudoXOF 2.98, sm3hash 1 |
| `FLIT128_REF` | 封装 | 52% | 3.8% | drng 1, pseudoXOF 3, pseudohash 1, sm3hash 3 |
| `FLIT128_REF` | 解封装 | 31% | 0.0% | pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `FLIT256_REF` | 密钥生成 | 28% | 2.7% | drng 2, pseudoXOF 3.01, sm3hash 1 |
| `FLIT256_REF` | 封装 | 42% | 1.8% | drng 1, pseudoXOF 3, pseudohash 1, sm3hash 3 |
| `FLIT256_REF` | 解封装 | 22% | 0.0% | pseudoXOF 3, pseudohash 1, sm3hash 1 |
| `FLIT512_REF` | 密钥生成 | 29% | 0.9% | drng 2, pseudoXOF 3.03, pseudohash 1 |
| `FLIT512_REF` | 封装 | 52% | 0.7% | drng 1, pseudoXOF 3, pseudohash 4 |
| `FLIT512_REF` | 解封装 | 27% | 0.0% | pseudoXOF 3, pseudohash 2 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `FLIT128_REF` | KAT 日志（sha256 `d2603a7876bbd60f…`） | `kat/kem-15/FLIT128_REF.log` |
| `FLIT128_REF` | 解封装计时 | `records/kem-15/FLIT128_REF__dec.json` |
| `FLIT128_REF` | 封装计时 | `records/kem-15/FLIT128_REF__enc.json` |
| `FLIT128_REF` | 密钥生成计时 | `records/kem-15/FLIT128_REF__keygen.json` |
| `FLIT128_REF` | 解封装哈希剖析 | `profile/kem-15/FLIT128_REF__dec.json` |
| `FLIT128_REF` | 封装哈希剖析 | `profile/kem-15/FLIT128_REF__enc.json` |
| `FLIT128_REF` | 密钥生成哈希剖析 | `profile/kem-15/FLIT128_REF__keygen.json` |
| `FLIT256_REF` | KAT 日志（sha256 `8f01977fc7f306e3…`） | `kat/kem-15/FLIT256_REF.log` |
| `FLIT256_REF` | 解封装计时 | `records/kem-15/FLIT256_REF__dec.json` |
| `FLIT256_REF` | 封装计时 | `records/kem-15/FLIT256_REF__enc.json` |
| `FLIT256_REF` | 密钥生成计时 | `records/kem-15/FLIT256_REF__keygen.json` |
| `FLIT256_REF` | 解封装哈希剖析 | `profile/kem-15/FLIT256_REF__dec.json` |
| `FLIT256_REF` | 封装哈希剖析 | `profile/kem-15/FLIT256_REF__enc.json` |
| `FLIT256_REF` | 密钥生成哈希剖析 | `profile/kem-15/FLIT256_REF__keygen.json` |
| `FLIT512_REF` | KAT 日志（sha256 `959bf686d8aadbde…`） | `kat/kem-15/FLIT512_REF.log` |
| `FLIT512_REF` | 解封装计时 | `records/kem-15/FLIT512_REF__dec.json` |
| `FLIT512_REF` | 封装计时 | `records/kem-15/FLIT512_REF__enc.json` |
| `FLIT512_REF` | 密钥生成计时 | `records/kem-15/FLIT512_REF__keygen.json` |
| `FLIT512_REF` | 解封装哈希剖析 | `profile/kem-15/FLIT512_REF__dec.json` |
| `FLIT512_REF` | 封装哈希剖析 | `profile/kem-15/FLIT512_REF__enc.json` |
| `FLIT512_REF` | 密钥生成哈希剖析 | `profile/kem-15/FLIT512_REF__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
