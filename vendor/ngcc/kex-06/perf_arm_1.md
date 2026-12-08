# kex-06 MAMBA-NIKE：AArch64 性能（系统 arm_1）

[English](<perf_arm_1-en.md>)

arm_1 性能 (`../performance/summary_arm_1.md`) › `kex-06` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101560625907453952.html)

按照 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构进行的独立测量，由测量方完成，而非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：密钥交换
- 算法：MAMBA-NIKE
- 测量的实现版本：参考实现
- 参数集：`MAMBA-NIKE-128`, `MAMBA-NIKE-192`, `MAMBA-NIKE-256`, `MAMBA-NIKE-384`, `MAMBA-NIKE-512`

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

计时前，每个库均使用提交的 KAT 向量完成核验（SHA-256 清单位于测试框架的 `kex-06/kat.sha256`）。

| 实例 | 构建标志 | KAT |
|---|---|---|
| `MAMBA-NIKE-128` | 按指南 | 通过 |
| `MAMBA-NIKE-192` | 按指南 | 通过 |
| `MAMBA-NIKE-256` | 按指南 | 通过 |
| `MAMBA-NIKE-384` | 按指南 | 通过 |
| `MAMBA-NIKE-512` | 按指南 | 通过 |

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作次数/秒 | 试次中位耗时 | n（试次数 × 迭代数） |
|---|---|---|---|---|---|---|
| `MAMBA-NIKE-128` | exchange | 6.83 M | 2.53 ms | 394 | 2.53 ms | 1245 (5 × 249) |
| `MAMBA-NIKE-128` | init_a | 1.36 M | 503 µs | 1.99e+03 | 503 µs | 1245 (5 × 249) |
| `MAMBA-NIKE-128` | init_b | 1.35 M | 514 µs | 1.94e+03 | 503 µs | 1245 (5 × 249) |
| `MAMBA-NIKE-128` | pass1 | 2.74 M | 1.02 ms | 985 | 1.02 ms | 1245 (5 × 249) |
| `MAMBA-NIKE-128` | derive_a | 4340 | 1.55 µs | 6.45e+05 | 1.55 µs | 1245 (5 × 249) |
| `MAMBA-NIKE-128` | derive_b | 1.38 M | 510 µs | 1.96e+03 | 510 µs | 1245 (5 × 249) |
| `MAMBA-NIKE-192` | exchange | 6.85 M | 2.54 ms | 394 | 2.54 ms | 1240 (5 × 248) |
| `MAMBA-NIKE-192` | init_a | 1.36 M | 505 µs | 1.98e+03 | 505 µs | 1240 (5 × 248) |
| `MAMBA-NIKE-192` | init_b | 1.36 M | 505 µs | 1.98e+03 | 505 µs | 1240 (5 × 248) |
| `MAMBA-NIKE-192` | pass1 | 2.75 M | 1.02 ms | 981 | 1.02 ms | 1240 (5 × 248) |
| `MAMBA-NIKE-192` | derive_a | 4325 | 1.56 µs | 6.39e+05 | 1.57 µs | 1240 (5 × 248) |
| `MAMBA-NIKE-192` | derive_b | 1.38 M | 511 µs | 1.96e+03 | 510 µs | 1240 (5 × 248) |
| `MAMBA-NIKE-256` | exchange | 6.90 M | 2.56 ms | 390 | 2.56 ms | 1225 (5 × 245) |
| `MAMBA-NIKE-256` | init_a | 1.38 M | 512 µs | 1.95e+03 | 512 µs | 1225 (5 × 245) |
| `MAMBA-NIKE-256` | init_b | 1.38 M | 517 µs | 1.93e+03 | 512 µs | 1225 (5 × 245) |
| `MAMBA-NIKE-256` | pass1 | 2.77 M | 1.03 ms | 974 | 1.03 ms | 1225 (5 × 245) |
| `MAMBA-NIKE-256` | derive_a | 4335 | 1.56 µs | 6.4e+05 | 1.56 µs | 1225 (5 × 245) |
| `MAMBA-NIKE-256` | derive_b | 1.38 M | 511 µs | 1.96e+03 | 510 µs | 1225 (5 × 245) |
| `MAMBA-NIKE-384` | exchange | 14.48 M | 5.4 ms | 185 | 5.38 ms | 585 (5 × 117) |
| `MAMBA-NIKE-384` | init_a | 2.87 M | 1.07 ms | 934 | 1.07 ms | 585 (5 × 117) |
| `MAMBA-NIKE-384` | init_b | 2.87 M | 1.07 ms | 934 | 1.07 ms | 585 (5 × 117) |
| `MAMBA-NIKE-384` | pass1 | 5.81 M | 2.16 ms | 464 | 2.16 ms | 585 (5 × 117) |
| `MAMBA-NIKE-384` | derive_a | 8567 | 3.11 µs | 3.21e+05 | 3.12 µs | 585 (5 × 117) |
| `MAMBA-NIKE-384` | derive_b | 2.92 M | 1.1 ms | 913 | 1.09 ms | 585 (5 × 117) |
| `MAMBA-NIKE-512` | exchange | 14.56 M | 5.49 ms | 182 | 5.55 ms | 570 (5 × 114) |
| `MAMBA-NIKE-512` | init_a | 2.90 M | 1.08 ms | 930 | 1.08 ms | 570 (5 × 114) |
| `MAMBA-NIKE-512` | init_b | 2.90 M | 1.08 ms | 929 | 1.08 ms | 570 (5 × 114) |
| `MAMBA-NIKE-512` | pass1 | 5.84 M | 2.17 ms | 462 | 2.17 ms | 570 (5 × 114) |
| `MAMBA-NIKE-512` | derive_a | 8579 | 3.12 µs | 3.2e+05 | 3.12 µs | 570 (5 × 114) |
| `MAMBA-NIKE-512` | derive_b | 2.92 M | 1.09 ms | 917 | 1.09 ms | 570 (5 × 114) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似估计；峰值内存采用进程内存高水位（VmHWM），其中包含基准测试驱动和 libc。因此，两者均为内存用量的上界估计，未单独隔离算法内存。

| 实例 | 操作 | 静态内存：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `MAMBA-NIKE-128` | exchange | 36856 | 3520 KiB | 3584 KiB |
| `MAMBA-NIKE-128` | init_a | 36856 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-128` | init_b | 36856 | 1764 KiB | 3844 KiB |
| `MAMBA-NIKE-128` | pass1 | 36856 | 3528 KiB | 3592 KiB |
| `MAMBA-NIKE-128` | derive_a | 36856 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-128` | derive_b | 36856 | 3520 KiB | 3584 KiB |
| `MAMBA-NIKE-192` | exchange | 36816 | 3620 KiB | 3684 KiB |
| `MAMBA-NIKE-192` | init_a | 36816 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-192` | init_b | 36816 | 3668 KiB | 3732 KiB |
| `MAMBA-NIKE-192` | pass1 | 36816 | 3504 KiB | 3568 KiB |
| `MAMBA-NIKE-192` | derive_a | 36816 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-192` | derive_b | 36816 | 3520 KiB | 3584 KiB |
| `MAMBA-NIKE-256` | exchange | 36816 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-256` | init_a | 36816 | 3628 KiB | 3692 KiB |
| `MAMBA-NIKE-256` | init_b | 36816 | 1764 KiB | 3868 KiB |
| `MAMBA-NIKE-256` | pass1 | 36816 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-256` | derive_a | 36816 | 1764 KiB | 1832 KiB |
| `MAMBA-NIKE-256` | derive_b | 36816 | 3656 KiB | 3720 KiB |
| `MAMBA-NIKE-384` | exchange | 40880 | 2116 KiB | 4096 KiB |
| `MAMBA-NIKE-384` | init_a | 40880 | 3644 KiB | 3796 KiB |
| `MAMBA-NIKE-384` | init_b | 40880 | 2112 KiB | 3912 KiB |
| `MAMBA-NIKE-384` | pass1 | 40880 | 2116 KiB | 2188 KiB |
| `MAMBA-NIKE-384` | derive_a | 40880 | 2116 KiB | 4076 KiB |
| `MAMBA-NIKE-384` | derive_b | 40880 | 2116 KiB | 4072 KiB |
| `MAMBA-NIKE-512` | exchange | 40880 | 2112 KiB | 4000 KiB |
| `MAMBA-NIKE-512` | init_a | 40880 | 3724 KiB | 3788 KiB |
| `MAMBA-NIKE-512` | init_b | 40880 | 2116 KiB | 2188 KiB |
| `MAMBA-NIKE-512` | pass1 | 40880 | 2116 KiB | 2188 KiB |
| `MAMBA-NIKE-512` | derive_a | 40880 | 2116 KiB | 4156 KiB |
| `MAMBA-NIKE-512` | derive_b | 40880 | 2112 KiB | 4168 KiB |

## 6. 传输与存储开销

带宽开销统计规范中的全部协议消息，并将每个必需公钥计入一次。公钥也属于传输字节；证书和传输层封装不计入。已发布的原始计时记录保持不变。

只需要响应方的长期公钥；该交换不认证发起方，因此不具有双向认证协议中的发起方认证。

| 实例 | 交互轮数 | 消息（字节；原始 API） | 协议消息字节数 | 公钥 A / B | 带宽开销（字节） | 长期 sk（API 容量） | 共享秘密 |
|---|---|---|---|---|---|---|---|
| `MAMBA-NIKE-128` | 1 | 1568 | 1568 | 0 / 1184 | 2752 | 3232 | 32 |
| `MAMBA-NIKE-192` | 1 | 1568 | 1568 | 0 / 1312 | 2880 | 3360 | 32 |
| `MAMBA-NIKE-256` | 1 | 1568 | 1568 | 0 / 1312 | 2880 | 3360 | 32 |
| `MAMBA-NIKE-384` | 1 | 3360 | 3360 | 0 / 2848 | 6208 | 6944 | 48 |
| `MAMBA-NIKE-512` | 1 | 3360 | 3360 | 0 / 2848 | 6208 | 6944 | 64 |

## 对称密码原语

调查 (`../performance/symmetric-survey.md`)结论：**绕过 ICCS**：使用 SHAKE128/256 + ChaCha20；仅在 -DKAT_BUILD 下使用 DRNG，否则使用 /dev/urandom

每次操作中用于 ICCS 占位哈希函数和 ICCS DRNG 的时间占比（参考构建，在同一次测量中使用链接期包装函数采集）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每次操作的调用次数 |
|---|---|---|---|---|
| `MAMBA-NIKE-128` | exchange | 0.0% | 0.4% | drng 6 |
| `MAMBA-NIKE-192` | exchange | 0.0% | 0.4% | drng 6 |
| `MAMBA-NIKE-256` | exchange | 0.0% | 0.4% | drng 6 |
| `MAMBA-NIKE-384` | exchange | 0.0% | 0.2% | drng 6 |
| `MAMBA-NIKE-512` | exchange | 0.0% | 0.2% | drng 6 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录命令、环境和试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `MAMBA-NIKE-128` | KAT 日志 (sha256 `e8e1294b89f3dc9d…`) | `kat/kex-06/MAMBA-NIKE-128.log` |
| `MAMBA-NIKE-128` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-128__derive_a.json` |
| `MAMBA-NIKE-128` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-128__derive_b.json` |
| `MAMBA-NIKE-128` | exchange 计时 | `records/kex-06/MAMBA-NIKE-128__exchange.json` |
| `MAMBA-NIKE-128` | init_a 计时 | `records/kex-06/MAMBA-NIKE-128__init_a.json` |
| `MAMBA-NIKE-128` | init_b 计时 | `records/kex-06/MAMBA-NIKE-128__init_b.json` |
| `MAMBA-NIKE-128` | pass1 计时 | `records/kex-06/MAMBA-NIKE-128__pass1.json` |
| `MAMBA-NIKE-128` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-128__exchange.json` |
| `MAMBA-NIKE-192` | KAT 日志 (sha256 `4893aa52bd3d2c2e…`) | `kat/kex-06/MAMBA-NIKE-192.log` |
| `MAMBA-NIKE-192` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-192__derive_a.json` |
| `MAMBA-NIKE-192` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-192__derive_b.json` |
| `MAMBA-NIKE-192` | exchange 计时 | `records/kex-06/MAMBA-NIKE-192__exchange.json` |
| `MAMBA-NIKE-192` | init_a 计时 | `records/kex-06/MAMBA-NIKE-192__init_a.json` |
| `MAMBA-NIKE-192` | init_b 计时 | `records/kex-06/MAMBA-NIKE-192__init_b.json` |
| `MAMBA-NIKE-192` | pass1 计时 | `records/kex-06/MAMBA-NIKE-192__pass1.json` |
| `MAMBA-NIKE-192` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-192__exchange.json` |
| `MAMBA-NIKE-256` | KAT 日志 (sha256 `8c4070e20021de1c…`) | `kat/kex-06/MAMBA-NIKE-256.log` |
| `MAMBA-NIKE-256` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-256__derive_a.json` |
| `MAMBA-NIKE-256` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-256__derive_b.json` |
| `MAMBA-NIKE-256` | exchange 计时 | `records/kex-06/MAMBA-NIKE-256__exchange.json` |
| `MAMBA-NIKE-256` | init_a 计时 | `records/kex-06/MAMBA-NIKE-256__init_a.json` |
| `MAMBA-NIKE-256` | init_b 计时 | `records/kex-06/MAMBA-NIKE-256__init_b.json` |
| `MAMBA-NIKE-256` | pass1 计时 | `records/kex-06/MAMBA-NIKE-256__pass1.json` |
| `MAMBA-NIKE-256` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-256__exchange.json` |
| `MAMBA-NIKE-384` | KAT 日志 (sha256 `bf883e0a813b9569…`) | `kat/kex-06/MAMBA-NIKE-384.log` |
| `MAMBA-NIKE-384` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-384__derive_a.json` |
| `MAMBA-NIKE-384` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-384__derive_b.json` |
| `MAMBA-NIKE-384` | exchange 计时 | `records/kex-06/MAMBA-NIKE-384__exchange.json` |
| `MAMBA-NIKE-384` | init_a 计时 | `records/kex-06/MAMBA-NIKE-384__init_a.json` |
| `MAMBA-NIKE-384` | init_b 计时 | `records/kex-06/MAMBA-NIKE-384__init_b.json` |
| `MAMBA-NIKE-384` | pass1 计时 | `records/kex-06/MAMBA-NIKE-384__pass1.json` |
| `MAMBA-NIKE-384` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-384__exchange.json` |
| `MAMBA-NIKE-512` | KAT 日志 (sha256 `f6fd1a56cbfb5a0b…`) | `kat/kex-06/MAMBA-NIKE-512.log` |
| `MAMBA-NIKE-512` | derive_a 计时 | `records/kex-06/MAMBA-NIKE-512__derive_a.json` |
| `MAMBA-NIKE-512` | derive_b 计时 | `records/kex-06/MAMBA-NIKE-512__derive_b.json` |
| `MAMBA-NIKE-512` | exchange 计时 | `records/kex-06/MAMBA-NIKE-512__exchange.json` |
| `MAMBA-NIKE-512` | init_a 计时 | `records/kex-06/MAMBA-NIKE-512__init_a.json` |
| `MAMBA-NIKE-512` | init_b 计时 | `records/kex-06/MAMBA-NIKE-512__init_b.json` |
| `MAMBA-NIKE-512` | pass1 计时 | `records/kex-06/MAMBA-NIKE-512__pass1.json` |
| `MAMBA-NIKE-512` | exchange 哈希性能剖析 | `profile/kex-06/MAMBA-NIKE-512__exchange.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
