# sign-25 SQIsign2D2：AArch64 性能（系统 arm_1）

[English](perf_arm_1-en.md)

性能 arm_1 (`../performance/summary_arm_1.md`) › `sign-25` · 方法 (`../performance/method_arm_1.md`) · [NICCS 页面](https://www.niccs.org.cn/niccs/Round1Additional/pc/content/content_2101561096361562112.html)

独立测量，按 NICCS ARM 自评指南 §3.5 (1)–(7) 的结构组织。此处并非提交方自评。

## 1. 基本信息

- 类别：公钥算法；功能：数字签名
- 算法：SQIsign2D2
- 测量的实现版本：参考实现
- 参数集：`SQISign2Dsquare-Level1-eff_compressed`, `SQISign2Dsquare-Level1-eff_uncompressed`, `SQISign2Dsquare-Level1-sec_compressed`, `SQISign2Dsquare-Level1-sec_uncompressed`, `SQISign2Dsquare-Level2-eff_compressed`, `SQISign2Dsquare-Level2-eff_uncompressed`, `SQISign2Dsquare-Level2-sec_compressed`, `SQISign2Dsquare-Level2-sec_uncompressed`, `SQISign2Dsquare-Level3-eff_compressed`, `SQISign2Dsquare-Level3-eff_uncompressed`, `SQISign2Dsquare-Level3-sec_compressed`, `SQISign2Dsquare-Level3-sec_uncompressed`, `SQISign2Dsquare-Level5-eff_compressed`, `SQISign2Dsquare-Level5-eff_uncompressed`, `SQISign2Dsquare-Level5-sec_compressed`, `SQISign2Dsquare-Level5-sec_uncompressed`

## 2. 测评环境

| 项目 | 值 |
|---|---|
| 处理器 | Qualcomm Oryon（CPU 2，单核） |
| 机器 | ASUS Vivobook S 15 |
| 时钟 | 固定 2.71 GHz（调频策略为 performance，最低频率 = 最高频率），关闭加速，无 SMT |
| 内存 | 30562 MiB |
| 操作系统 / 内核 | Ubuntu 26.04.1 LTS / 7.0.0-34-generic |
| 编译器 / 构建工具 | gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0 / cmake 版本 4.2.3 |
| 测量开始 / 结束时间（UTC） | 2026-09-28T15:05:46 / 2026-09-29T08:43:52 |

## 3. 功能测试（KAT）

计时前，逐库对照提交的 KAT 向量进行检查（测试框架中的 SHA-256 清单 `sign-25/kat.sha256`）。

| 实例 | 构建选项 | KAT |
|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level1-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level2-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 测试框架默认配置 | 密码功能失败 [1] |
| `SQISign2Dsquare-Level2-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-eff_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-sec_compressed` | 指南配置 | 通过 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 指南配置 | 通过 |

[1] 密码功能失败：验签结果由栈中残留内容决定，导致 sig_verify 接受被修改的消息（已确认问题 sign-25-1）。密钥生成和签名正常计时；验签耗时对应有缺陷的验证器。仍对这些实例计时，但其输出未经验证。

## 4. 性能

| 实例 | 操作 | 平均周期数 | 平均耗时 | 操作数/秒 | 试次中位数 | n（试次数 × 迭代次数） |
|---|---|---|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成 | 46.24 M | 17.2 ms | 58.2 | 17.2 ms | 190 (5 × 38) |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名 | 152.62 M | 56.7 ms | 17.6 | 56.6 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签 | 32.94 M | 12.2 ms | 81.7 | 12.2 ms | 255 (5 × 51) |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成 | 25.48 M | 9.46 ms | 106 | 9.46 ms | 345 (5 × 69) |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名 | 137.80 M | 51.2 ms | 19.5 | 51.2 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签 | 29.13 M | 10.8 ms | 92.3 | 10.8 ms | 295 (5 × 59) |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成 | 66.74 M | 24.8 ms | 40.4 | 24.8 ms | 125 (5 × 25) |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名 | 218.62 M | 81.2 ms | 12.3 | 81.1 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签 | 46.54 M | 17.3 ms | 57.8 | 17.3 ms | 180 (5 × 36) |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成 | 35.06 M | 13 ms | 76.8 | 13 ms | 255 (5 × 51) |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名 | 197.49 M | 73.3 ms | 13.6 | 72.9 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签 | 41.53 M | 15.4 ms | 64.7 | 15.4 ms | 205 (5 × 41) |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成 | 43.05 M | 16 ms | 62.5 | 15.9 ms | 210 (5 × 42) |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名 | 140.46 M | 52.3 ms | 19.1 | 52.2 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签 | 33.54 M | 12.5 ms | 80.1 | 12.4 ms | 255 (5 × 51) |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成 | 23.15 M | 8.61 ms | 116 | 8.61 ms | 380 (5 × 76) |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名 | 132.36 M | 49.2 ms | 20.3 | 49.1 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签 | 30.45 M | 11.3 ms | 88.2 | 11.3 ms | 285 (5 × 57) |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成 | 104.76 M | 38.9 ms | 25.7 | 38.5 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名 | 330.48 M | 123 ms | 8.14 | 123 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签 | 81.97 M | 30.5 ms | 32.8 | 30.4 ms | 105 (5 × 21) |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成 | 55.03 M | 20.5 ms | 48.9 | 20.3 ms | 160 (5 × 32) |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名 | 296.46 M | 110 ms | 9.08 | 110 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签 | 64.82 M | 24.1 ms | 41.5 | 24.1 ms | 135 (5 × 27) |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成 | 226.27 M | 84 ms | 11.9 | 84.7 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名 | 763.78 M | 284 ms | 3.52 | 281 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签 | 174.05 M | 64.9 ms | 15.4 | 64.8 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成 | 116.22 M | 43.2 ms | 23.2 | 43.1 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名 | 694.01 M | 258 ms | 3.88 | 257 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签 | 156.24 M | 58.3 ms | 17.1 | 58.2 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成 | 286.29 M | 106 ms | 9.41 | 106 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名 | 930.37 M | 346 ms | 2.89 | 344 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签 | 202.27 M | 75.5 ms | 13.3 | 75.4 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成 | 152.02 M | 56.5 ms | 17.7 | 55.9 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名 | 846.47 M | 314 ms | 3.18 | 314 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签 | 182.01 M | 67.9 ms | 14.7 | 67.9 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成 | 1.70 G | 631 ms | 1.59 | 626 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名 | 5.52 G | 2.05 s | 0.487 | 2.05 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签 | 1.20 G | 447 ms | 2.24 | 448 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成 | 886.76 M | 330 ms | 3.03 | 330 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名 | 5.02 G | 1.86 s | 0.536 | 1.86 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签 | 1.05 G | 391 ms | 2.56 | 391 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成 | 2.04 G | 759 ms | 1.32 | 759 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名 | 6.53 G | 2.43 s | 0.412 | 2.42 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签 | 1.44 G | 535 ms | 1.87 | 535 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成 | 1.10 G | 407 ms | 2.46 | 407 ms | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名 | 5.94 G | 2.2 s | 0.454 | 2.2 s | 100 (5 × 20) |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签 | 1.24 G | 461 ms | 2.17 | 461 ms | 100 (5 × 20) |

## 5. 资源消耗

静态内存以库的可加载 ELF 段近似；峰值内存为进程历史最高值（VmHWM），包含基准测试驱动和 libc。因此两者都是上界近似值，而非单独的算法内存占用。

| 实例 | 操作 | 静态：ELF 映像（字节） | 基线 RSS | 峰值 RSS |
|---|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成 | 244300 | 1600 KiB | 13900 KiB |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名 | 244300 | 2380 KiB | 36036 KiB |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签 | 244300 | 5428 KiB | 30852 KiB |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成 | 242452 | 1600 KiB | 20756 KiB |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名 | 242452 | 2364 KiB | 26072 KiB |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签 | 242452 | 5104 KiB | 33888 KiB |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成 | 245652 | 1600 KiB | 12980 KiB |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名 | 245652 | 4476 KiB | 43128 KiB |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签 | 245652 | 5780 KiB | 29784 KiB |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成 | 243436 | 1600 KiB | 19612 KiB |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名 | 243436 | 2416 KiB | 29472 KiB |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签 | 243436 | 5348 KiB | 31724 KiB |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成 | 249780 | 1644 KiB | 20972 KiB |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名 | 249780 | 4264 KiB | 49920 KiB |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签 | 249780 | 6076 KiB | 44280 KiB |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成 | 244092 | 1604 KiB | 31588 KiB |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名 | 244092 | 4252 KiB | 34780 KiB |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签 | 244092 | 5616 KiB | 48436 KiB |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成 | 257000 | 1652 KiB | 14648 KiB |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名 | 257000 | 2548 KiB | 60620 KiB |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签 | 257000 | 7220 KiB | 28264 KiB |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成 | 254912 | 1652 KiB | 19744 KiB |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名 | 254912 | 4324 KiB | 42828 KiB |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签 | 254912 | 5840 KiB | 32900 KiB |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成 | 285600 | 1664 KiB | 23720 KiB |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名 | 285600 | 4912 KiB | 98308 KiB |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签 | 285600 | 9532 KiB | 35648 KiB |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成 | 287688 | 1600 KiB | 24852 KiB |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名 | 287688 | 2860 KiB | 69340 KiB |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签 | 287688 | 7544 KiB | 36908 KiB |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成 | 287400 | 1668 KiB | 26776 KiB |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名 | 287400 | 5028 KiB | 103084 KiB |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签 | 287400 | 8564 KiB | 39992 KiB |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成 | 285200 | 1668 KiB | 26232 KiB |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名 | 285200 | 5000 KiB | 74896 KiB |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签 | 285200 | 9144 KiB | 37340 KiB |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成 | 379276 | 1736 KiB | 66124 KiB |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名 | 379276 | 4884 KiB | 318056 KiB |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签 | 379276 | 21136 KiB | 121460 KiB |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成 | 377252 | 1736 KiB | 67652 KiB |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名 | 377252 | 4832 KiB | 221644 KiB |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签 | 377252 | 16432 KiB | 116748 KiB |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成 | 395048 | 1736 KiB | 79260 KiB |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名 | 395048 | 7180 KiB | 357824 KiB |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签 | 395048 | 24692 KiB | 135668 KiB |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成 | 392424 | 1736 KiB | 71344 KiB |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名 | 392424 | 7124 KiB | 254732 KiB |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签 | 392424 | 17584 KiB | 128528 KiB |

## 6. 传输与存储开销

对外公钥、密文和签名尺寸采用整理后的 `performance/external_sizes.csv` 目录；私钥和共享秘密长度仍采用 API 数值。差异见尺寸审计 (`../performance/EXTERNAL_SIZE_AUDIT.md`)。

| 实例 | 公钥 | 私钥 | 签名 |
|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 65 | 240 | 168 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 64 | 488 | 200 |
| `SQISign2Dsquare-Level1-sec_compressed` | 69 | 257 | 178 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 68 | 521 | 212 |
| `SQISign2Dsquare-Level2-eff_compressed` | 81 | 298 | 208 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 80 | 610 | 248 |
| `SQISign2Dsquare-Level2-sec_compressed` | 85 | 315 | 218 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 84 | 643 | 260 |
| `SQISign2Dsquare-Level3-eff_compressed` | 129 | 468 | 326 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 128 | 976 | 392 |
| `SQISign2Dsquare-Level3-sec_compressed` | 133 | 489 | 338 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 132 | 1009 | 404 |
| `SQISign2Dsquare-Level5-eff_compressed` | 257 | 936 | 648 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 256 | 1952 | 776 |
| `SQISign2Dsquare-Level5-sec_compressed` | 269 | 982 | 678 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 268 | 2046 | 812 |

## 对称原语

调研 (`../performance/symmetric-survey.md`)结论：**仅 ICCS**

每项操作在 ICCS 占位哈希函数及 ICCS DRNG 中消耗的时间占比（参考构建，使用链接时包装函数在同一次运行中测量）：

| 实例 | 操作 | pseudohash/XOF/sm3 | DRNG | 每项操作的调用次数 |
|---|---|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成 | 0.0% | 2.3% | drng 256 |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名 | 0.4% | 1.3% | drng 479, pseudohash 50.9 |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签 | 1.2% | 0.0% | pseudohash 32 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成 | 0.0% | 4.3% | drng 256 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名 | 0.4% | 1.5% | drng 496, pseudohash 42.2 |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签 | 1.3% | 0.0% | pseudohash 32 |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成 | 0.0% | 1.7% | drng 260 |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名 | 0.0% | 1.1% | drng 580, pseudohash 1.81 |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成 | 0.0% | 3.4% | drng 285 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名 | 0.0% | 0.8% | drng 389, pseudohash 2.28 |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成 | 0.0% | 2.9% | drng 290 |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名 | 3.2% | 1.2% | drng 392, pseudohash 371 |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签 | 18% | 0.0% | pseudohash 512 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成 | 0.0% | 5.1% | drng 274 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名 | 3.1% | 1.3% | drng 417, pseudohash 333 |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签 | 20% | 0.0% | pseudohash 512 |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成 | 0.0% | 1.5% | drng 365 |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名 | 0.0% | 0.5% | drng 408, pseudohash 2.45 |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成 | 0.0% | 2.8% | drng 348 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名 | 0.0% | 0.5% | drng 373, pseudohash 2.17 |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成 | 0.0% | 1.0% | drng 512 |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名 | 1.1% | 0.4% | drng 742, pseudohash 717 |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签 | 7.1% | 0.0% | pseudohash 1.02e+03 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成 | 0.0% | 2.0% | drng 543 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名 | 1.2% | 0.5% | drng 749, pseudohash 717 |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签 | 7.9% | 0.0% | pseudohash 1.02e+03 |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成 | 0.0% | 0.8% | drng 567 |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名 | 0.0% | 0.1% | drng 260, pseudohash 1.5 |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成 | 0.0% | 1.6% | drng 572 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名 | 0.0% | 0.2% | drng 386, pseudohash 1.6 |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成 | 0.0% | 0.3% | drng 1.32e+03 |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名 | 0.1% | 0.1% | drng 1.25e+03, pseudohash 171 |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签 | 0.8% | 0.0% | pseudohash 256 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成 | 0.0% | 0.5% | drng 1.09e+03 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名 | 0.1% | 0.2% | drng 2.01e+03, pseudohash 171 |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签 | 0.9% | 0.0% | pseudohash 256 |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成 | 0.0% | 0.5% | drng 2.29e+03 |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名 | 0.0% | 0.1% | drng 1.25e+03, pseudohash 1 |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成 | 0.0% | 1.0% | drng 2.18e+03 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名 | 0.0% | 0.1% | drng 1.27e+03, pseudohash 1 |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签 | 0.0% | 0.0% | pseudohash 1 |

## 7. 原始证据索引

路径相对于[测试框架](https://github.com/ngcc-dev/ngcc-harness)中的 `performance/data/arm_1/`；每个 JSON 文件记录相应命令、环境与试次。

| 实例 | 项目 | 文件 |
|---|---|---|
| `SQISign2Dsquare-Level1-eff_compressed` | KAT 日志（sha256 `d0727a7c6c8acc8c…`） | `kat/sign-25/SQISign2Dsquare-Level1-eff_compressed.log` |
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | KAT 日志（sha256 `0ed07e3b7ebbd08e…`） | `kat/sign-25/SQISign2Dsquare-Level1-eff_uncompressed.log` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | KAT 日志（sha256 `42e996000006eb7d…`） | `kat/sign-25/SQISign2Dsquare-Level1-sec_compressed.log` |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | KAT 日志（sha256 `f3eeb0dfa059b3ef…`） | `kat/sign-25/SQISign2Dsquare-Level1-sec_uncompressed.log` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level1-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level1-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | KAT 日志（sha256 `35a55a2943bd8ffe…`） | `kat/sign-25/SQISign2Dsquare-Level2-eff_compressed.log` |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | KAT 日志（sha256 `b9d3e5cebc4cca2b…`） | `kat/sign-25/SQISign2Dsquare-Level2-eff_uncompressed.log` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | KAT 日志（sha256 `53672d9ecdbb8769…`） | `kat/sign-25/SQISign2Dsquare-Level2-sec_compressed.log` |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | KAT 日志（sha256 `090070761f5e825a…`） | `kat/sign-25/SQISign2Dsquare-Level2-sec_uncompressed.log` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level2-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level2-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | KAT 日志（sha256 `971e729d9baf58f2…`） | `kat/sign-25/SQISign2Dsquare-Level3-eff_compressed.log` |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | KAT 日志（sha256 `68144b96157acabd…`） | `kat/sign-25/SQISign2Dsquare-Level3-eff_uncompressed.log` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | KAT 日志（sha256 `17edb2c11994c4d9…`） | `kat/sign-25/SQISign2Dsquare-Level3-sec_compressed.log` |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | KAT 日志（sha256 `1233c671b3737ab3…`） | `kat/sign-25/SQISign2Dsquare-Level3-sec_uncompressed.log` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level3-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level3-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | KAT 日志（sha256 `ae094d284f37edd1…`） | `kat/sign-25/SQISign2Dsquare-Level5-eff_compressed.log` |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_compressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_compressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | KAT 日志（sha256 `faeea9df987c95f7…`） | `kat/sign-25/SQISign2Dsquare-Level5-eff_uncompressed.log` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-eff_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-eff_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | KAT 日志（sha256 `0166dfec32c1bf31…`） | `kat/sign-25/SQISign2Dsquare-Level5-sec_compressed.log` |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_compressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_compressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_compressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_compressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | KAT 日志（sha256 `738bd2ee8cf1c6df…`） | `kat/sign-25/SQISign2Dsquare-Level5-sec_uncompressed.log` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签计时 | `records/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__verify.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 密钥生成哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__keygen.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 签名哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__sign.json` |
| `SQISign2Dsquare-Level5-sec_uncompressed` | 验签哈希剖析 | `profile/sign-25/SQISign2Dsquare-Level5-sec_uncompressed__verify.json` |

脚本位于[测试框架](https://github.com/ngcc-dev/ngcc-harness)：`performance/campaign.py`、`performance/ngcc_perf.c`、`performance/hashprof/`。
