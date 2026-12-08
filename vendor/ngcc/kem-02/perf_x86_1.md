# kem-02 Amoeba：x86-64 性能（系统 x86_1）

[English](perf_x86_1-en.md)

性能 x86_1 (`../performance/summary_x86_1.md`) › `kem-02` · 方法 (`../performance/method_x86_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560843117875200.html)

按照 NICCS x86 自评指南 §3.5 (1)–(7) 的结构进行独立测量，并非提交者自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥封装
- 算法：Amoeba
- 实测实现版本：参考实现
- 参数集：`Amoeba128`, `Amoeba192`, `Amoeba256`, `Amoeba384`, `Amoeba512`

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

计时前，每个库都与提交的 KAT 测试向量进行核对（测试框架中的 SHA-256 清单为 `kem-02/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `Amoeba128` | 指南 | PASS |
| `Amoeba192` | 指南 | PASS |
| `Amoeba256` | 指南 | PASS |
| `Amoeba384` | 指南 | PASS |
| `Amoeba512` | 指南 | PASS |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 每秒操作数 | 试次中位数 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `Amoeba128` | 密钥生成 | 379.2 k | 181 µs | 5.52e+03 | 181 µs | 26520 (5 × 5304) |
| `Amoeba128` | 封装 | 525.7 k | 251 µs | 3.98e+03 | 251 µs | 19350 (5 × 3870) |
| `Amoeba128` | 解封装 | 590.4 k | 282 µs | 3.55e+03 | 282 µs | 17215 (5 × 3443) |
| `Amoeba192` | 密钥生成 | 516.8 k | 247 µs | 4.05e+03 | 247 µs | 19470 (5 × 3894) |
| `Amoeba192` | 封装 | 732.8 k | 350 µs | 2.86e+03 | 350 µs | 14070 (5 × 2814) |
| `Amoeba192` | 解封装 | 832.4 k | 398 µs | 2.51e+03 | 398 µs | 12320 (5 × 2464) |
| `Amoeba256` | 密钥生成 | 622.2 k | 297 µs | 3.36e+03 | 297 µs | 12970 (5 × 2594) |
| `Amoeba256` | 封装 | 858.4 k | 410 µs | 2.44e+03 | 410 µs | 11880 (5 × 2376) |
| `Amoeba256` | 解封装 | 993.2 k | 474 µs | 2.11e+03 | 474 µs | 10325 (5 × 2065) |
| `Amoeba384` | 密钥生成 | 923.9 k | 441 µs | 2.27e+03 | 441 µs | 10820 (5 × 2164) |
| `Amoeba384` | 封装 | 1.28 M | 610 µs | 1.64e+03 | 610 µs | 8035 (5 × 1607) |
| `Amoeba384` | 解封装 | 1.49 M | 713 µs | 1.4e+03 | 713 µs | 6950 (5 × 1390) |
| `Amoeba512` | 密钥生成 | 1.21 M | 577 µs | 1.73e+03 | 577 µs | 8440 (5 × 1688) |
| `Amoeba512` | 封装 | 1.66 M | 791 µs | 1.26e+03 | 791 µs | 6250 (5 × 1250) |
| `Amoeba512` | 解封装 | 1.94 M | 925 µs | 1.08e+03 | 925 µs | 5405 (5 × 1081) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存为进程的内存高水位（VmHWM），包含基准测试驱动程序和 libc。因此，两者都是内存上界的近似指标，并非算法自身的独立内存用量。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `Amoeba128` | 密钥生成 | 51409 | 1716 KiB | 1804 KiB |
| `Amoeba128` | 封装 | 51409 | 1704 KiB | 1832 KiB |
| `Amoeba128` | 解封装 | 51409 | 1716 KiB | 1780 KiB |
| `Amoeba192` | 密钥生成 | 51641 | 1724 KiB | 1808 KiB |
| `Amoeba192` | 封装 | 51641 | 1732 KiB | 1796 KiB |
| `Amoeba192` | 解封装 | 51641 | 1736 KiB | 1800 KiB |
| `Amoeba256` | 密钥生成 | 51489 | 1672 KiB | 1816 KiB |
| `Amoeba256` | 封装 | 51489 | 1732 KiB | 1848 KiB |
| `Amoeba256` | 解封装 | 51489 | 1660 KiB | 1788 KiB |
| `Amoeba384` | 密钥生成 | 51617 | 1716 KiB | 1804 KiB |
| `Amoeba384` | 封装 | 51617 | 1756 KiB | 1824 KiB |
| `Amoeba384` | 解封装 | 51617 | 1768 KiB | 1872 KiB |
| `Amoeba512` | 密钥生成 | 51649 | 1728 KiB | 1864 KiB |
| `Amoeba512` | 封装 | 51649 | 1800 KiB | 1884 KiB |
| `Amoeba512` | 解封装 | 51649 | 1804 KiB | 1872 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥与共享秘密长度仍采用 API 的数值。存在差异时，请参阅尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 密文 | 共享秘密 |
|---|---|---|---|---|
| `Amoeba128` | 784 | 1712 | 1047 | 64 |
| `Amoeba192` | 1144 | 2504 | 1581 | 64 |
| `Amoeba256` | 1648 | 3440 | 1833 | 64 |
| `Amoeba384` | 2440 | 5096 | 2769 | 64 |
| `Amoeba512` | 3520 | 7040 | 3914 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**ICCS-only**

每项操作中 ICCS 占位哈希函数和 ICCS DRNG 所占的耗时比例（参考构建，使用链接时包装器在同一轮运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `Amoeba128` | 密钥生成 | 74% | 3.2% | drng 2, pseudoXOF 20.5 |
| `Amoeba128` | 封装 | 71% | 1.2% | drng 1, pseudoXOF 23, sm3hash 4 |
| `Amoeba128` | 解封装 | 63% | 0.0% | pseudoXOF 23, sm3hash 4 |
| `Amoeba192` | 密钥生成 | 73% | 2.4% | drng 2, pseudoXOF 23.5 |
| `Amoeba192` | 封装 | 70% | 0.9% | drng 1, pseudoXOF 26, sm3hash 4 |
| `Amoeba192` | 解封装 | 61% | 0.0% | pseudoXOF 26, sm3hash 4 |
| `Amoeba256` | 密钥生成 | 71% | 2.0% | drng 2, pseudoXOF 26.5 |
| `Amoeba256` | 封装 | 67% | 0.7% | drng 1, pseudoXOF 28, sm3hash 4 |
| `Amoeba256` | 解封装 | 58% | 0.0% | pseudoXOF 28, sm3hash 4 |
| `Amoeba384` | 密钥生成 | 71% | 1.3% | drng 2, pseudoXOF 36.5 |
| `Amoeba384` | 封装 | 67% | 0.5% | drng 1, pseudoXOF 38, sm3hash 4 |
| `Amoeba384` | 解封装 | 57% | 0.0% | pseudoXOF 38, sm3hash 4 |
| `Amoeba512` | 密钥生成 | 71% | 1.0% | drng 2, pseudoXOF 46.6 |
| `Amoeba512` | 封装 | 67% | 0.4% | drng 1, pseudoXOF 47, sm3hash 4 |
| `Amoeba512` | 解封装 | 57% | 0.0% | pseudoXOF 47, sm3hash 4 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/x86_1/`；每个 JSON 文件都记录其命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `Amoeba128` | KAT 日志（sha256 `9df784e681bd251d…`） | `kat/kem-02/Amoeba128.log` |
| `Amoeba128` | 解封装计时 | `records/kem-02/Amoeba128__dec.json` |
| `Amoeba128` | 封装计时 | `records/kem-02/Amoeba128__enc.json` |
| `Amoeba128` | 密钥生成计时 | `records/kem-02/Amoeba128__keygen.json` |
| `Amoeba128` | 解封装哈希剖析 | `profile/kem-02/Amoeba128__dec.json` |
| `Amoeba128` | 封装哈希剖析 | `profile/kem-02/Amoeba128__enc.json` |
| `Amoeba128` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba128__keygen.json` |
| `Amoeba192` | KAT 日志（sha256 `2673db5fc79cdc84…`） | `kat/kem-02/Amoeba192.log` |
| `Amoeba192` | 解封装计时 | `records/kem-02/Amoeba192__dec.json` |
| `Amoeba192` | 封装计时 | `records/kem-02/Amoeba192__enc.json` |
| `Amoeba192` | 密钥生成计时 | `records/kem-02/Amoeba192__keygen.json` |
| `Amoeba192` | 解封装哈希剖析 | `profile/kem-02/Amoeba192__dec.json` |
| `Amoeba192` | 封装哈希剖析 | `profile/kem-02/Amoeba192__enc.json` |
| `Amoeba192` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba192__keygen.json` |
| `Amoeba256` | KAT 日志（sha256 `fad206a4adf6e8f7…`） | `kat/kem-02/Amoeba256.log` |
| `Amoeba256` | 解封装计时 | `records/kem-02/Amoeba256__dec.json` |
| `Amoeba256` | 封装计时 | `records/kem-02/Amoeba256__enc.json` |
| `Amoeba256` | 密钥生成计时 | `records/kem-02/Amoeba256__keygen.json` |
| `Amoeba256` | 解封装哈希剖析 | `profile/kem-02/Amoeba256__dec.json` |
| `Amoeba256` | 封装哈希剖析 | `profile/kem-02/Amoeba256__enc.json` |
| `Amoeba256` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba256__keygen.json` |
| `Amoeba384` | KAT 日志（sha256 `8b62f2f400a11253…`） | `kat/kem-02/Amoeba384.log` |
| `Amoeba384` | 解封装计时 | `records/kem-02/Amoeba384__dec.json` |
| `Amoeba384` | 封装计时 | `records/kem-02/Amoeba384__enc.json` |
| `Amoeba384` | 密钥生成计时 | `records/kem-02/Amoeba384__keygen.json` |
| `Amoeba384` | 解封装哈希剖析 | `profile/kem-02/Amoeba384__dec.json` |
| `Amoeba384` | 封装哈希剖析 | `profile/kem-02/Amoeba384__enc.json` |
| `Amoeba384` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba384__keygen.json` |
| `Amoeba512` | KAT 日志（sha256 `93f87a85af74a92b…`） | `kat/kem-02/Amoeba512.log` |
| `Amoeba512` | 解封装计时 | `records/kem-02/Amoeba512__dec.json` |
| `Amoeba512` | 封装计时 | `records/kem-02/Amoeba512__enc.json` |
| `Amoeba512` | 密钥生成计时 | `records/kem-02/Amoeba512__keygen.json` |
| `Amoeba512` | 解封装哈希剖析 | `profile/kem-02/Amoeba512__dec.json` |
| `Amoeba512` | 封装哈希剖析 | `profile/kem-02/Amoeba512__enc.json` |
| `Amoeba512` | 密钥生成哈希剖析 | `profile/kem-02/Amoeba512__keygen.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/campaign.py`、`performance/ngcc_perf.c` 和 `performance/hashprof/`。
