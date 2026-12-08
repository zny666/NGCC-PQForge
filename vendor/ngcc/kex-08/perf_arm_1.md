# kex-08 NIIKE：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-08` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560626184278016.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：NIIKE
- 测量的实现版本：参考实现
- 参数集：`NIIKE-lv128`, `NIIKE-lv256`

## 2. 评估环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟频率 | 固定为 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-08/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `NIIKE-lv128` | 按指南 | 通过 |
| `NIIKE-lv256` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `NIIKE-lv128` | exchange | 53.18 G | 19.7 s | 0.0507 | 19.7 s | 15 (5 × 3) |
| `NIIKE-lv128` | init_a | 14.53 G | 5.39 s | 0.185 | 5.38 s | 15 (5 × 3) |
| `NIIKE-lv128` | init_b | 14.68 G | 5.45 s | 0.184 | 5.41 s | 15 (5 × 3) |
| `NIIKE-lv128` | derive_a | 12.06 G | 4.47 s | 0.223 | 4.47 s | 15 (5 × 3) |
| `NIIKE-lv128` | derive_b | 12.15 G | 4.51 s | 0.222 | 4.49 s | 15 (5 × 3) |
| `NIIKE-lv256` | exchange | 848.72 G | 315 s | 0.00317 | 315 s | 1 (1 × 1) |
| `NIIKE-lv256` | init_a | 222.60 G | 83 s | 0.012 | 83 s | 1 (1 × 1) |
| `NIIKE-lv256` | init_b | 222.69 G | 83.1 s | 0.012 | 83.1 s | 1 (1 × 1) |
| `NIIKE-lv256` | derive_a | 201.98 G | 75 s | 0.0133 | 75 s | 1 (1 × 1) |
| `NIIKE-lv256` | derive_b | 202.12 G | 75 s | 0.0133 | 75 s | 1 (1 × 1) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `NIIKE-lv128` | exchange | 692528 | 2580 KiB | 2652 KiB |
| `NIIKE-lv128` | init_a | 692528 | 2580 KiB | 2652 KiB |
| `NIIKE-lv128` | init_b | 692528 | 2580 KiB | 4580 KiB |
| `NIIKE-lv128` | derive_a | 692528 | 2576 KiB | 2648 KiB |
| `NIIKE-lv128` | derive_b | 692528 | 2580 KiB | 2652 KiB |
| `NIIKE-lv256` | exchange | 997992 | 4820 KiB | 4888 KiB |
| `NIIKE-lv256` | init_a | 997992 | 4308 KiB | 6356 KiB |
| `NIIKE-lv256` | init_b | 997992 | 4248 KiB | 6360 KiB |
| `NIIKE-lv256` | derive_a | 997992 | 4820 KiB | 4888 KiB |
| `NIIKE-lv256` | derive_b | 997992 | 4632 KiB | 6680 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

NIIKE 不发送独立的协议消息，但需要双方公钥。规范列出的密钥长度为 4,030/8,943 字节，提交实现的外部编码为 4,160/8,960 字节；本表采用后者。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `NIIKE-lv128` | 0 | 0 / 0 / 0 | 0 | 4160 / 4160 | 8320 | 196 | 64 |
| `NIIKE-lv256` | 0 | 0 / 0 / 0 | 0 | 8960 / 8960 | 17920 | 336 | 128 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**绕过 ICCS**：完全没有哈希或 KDF，直接使用原始 j-不变量（已知问题 kex-08-1）

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `NIIKE-lv128` | exchange | 0.0% | 0.0% | drng 174 |
| `NIIKE-lv256` | exchange | 0.0% | 0.0% | drng 296 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `NIIKE-lv128` | KAT 日志 (sha256 `9f077a258eb6d903…`) | `kat/kex-08/NIIKE-lv128.log` |
| `NIIKE-lv128` | derive_a 计时 | `records/kex-08/NIIKE-lv128__derive_a.json` |
| `NIIKE-lv128` | derive_b 计时 | `records/kex-08/NIIKE-lv128__derive_b.json` |
| `NIIKE-lv128` | exchange 计时 | `records/kex-08/NIIKE-lv128__exchange.json` |
| `NIIKE-lv128` | init_a 计时 | `records/kex-08/NIIKE-lv128__init_a.json` |
| `NIIKE-lv128` | init_b 计时 | `records/kex-08/NIIKE-lv128__init_b.json` |
| `NIIKE-lv128` | exchange 哈希性能剖析 | `profile/kex-08/NIIKE-lv128__exchange.json` |
| `NIIKE-lv256` | KAT 日志 (sha256 `de0f3d574c7621e6…`) | `kat/kex-08/NIIKE-lv256.log` |
| `NIIKE-lv256` | derive_a 计时 | `records/kex-08/NIIKE-lv256__derive_a.json` |
| `NIIKE-lv256` | derive_b 计时 | `records/kex-08/NIIKE-lv256__derive_b.json` |
| `NIIKE-lv256` | exchange 计时 | `records/kex-08/NIIKE-lv256__exchange.json` |
| `NIIKE-lv256` | init_a 计时 | `records/kex-08/NIIKE-lv256__init_a.json` |
| `NIIKE-lv256` | init_b 计时 | `records/kex-08/NIIKE-lv256__init_b.json` |
| `NIIKE-lv256` | exchange 哈希性能剖析 | `profile/kex-08/NIIKE-lv256__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
