# RRLWR KEM Toom-Cook-4

[English](README-en.md)

此实现的环算术路径使用 Toom-Cook-4 多项式乘法。多项式系数采用 16 位存储，当前乘法路径将 Toom-Cook-4 乘积直接累积到 `ring_mul_Awin` 的行累加器中。

## 测试 CPU

CPU 信息通过在各基准机器上运行 `lscpu` 收集。

### 参考机器：Intel Xeon E5-2686 v4（Broadwell-EP）

| 字段 | 值 |
| --- | --- |
| 架构 | x86_64 |
| CPU 型号 | Intel(R) Xeon(R) CPU E5-2686 v4 @ 2.30GHz |
| 微架构 | **Broadwell-EP**（Xeon E5-2600 v4，代号 Broadwell） |
| 逻辑 CPU 数 | 2 |
| 每插槽核心数 | 2 |
| 每核心线程数 | 1 |
| 插槽数 | 1 |
| L1d 缓存 | 64 KiB（2 个实例） |
| L1i 缓存 | 64 KiB（2 个实例） |
| L2 缓存 | 512 KiB（2 个实例） |
| L3 缓存 | 45 MiB（1 个实例） |
| 虚拟机监控器 | Xen |
| AVX2 | 支持 |

### 补充机器：Intel Xeon E5-2666 v3（Haswell-EP）

| 字段 | 值 |
| --- | --- |
| 架构 | x86_64 |
| CPU 型号 | Intel(R) Xeon(R) CPU E5-2666 v3 @ 2.90GHz |
| 微架构 | **Haswell-EP**（Xeon E5-2600 v3，代号 Haswell；系列 6，型号 63） |
| 逻辑 CPU 数 | 2 |
| 每插槽核心数 | 1 |
| 每核心线程数 | 2 |
| 插槽数 | 1 |
| L1d 缓存 | 32 KiB（1 个实例） |
| L1i 缓存 | 32 KiB（1 个实例） |
| L2 缓存 | 256 KiB（1 个实例） |
| L3 缓存 | 25 MiB（1 个实例） |
| 虚拟机监控器 | Xen |
| AVX2 | 支持 |

### 补充机器：Intel Xeon Platinum 8475B（Sapphire Rapids）

| 字段 | 值 |
| --- | --- |
| 架构 | x86_64 |
| CPU 型号 | Intel(R) Xeon(R) Platinum 8475B |
| 微架构 | **Sapphire Rapids**（Xeon Platinum 8400，系列 6，型号 143） |
| 逻辑 CPU 数 | 192（2 个插槽 × 48 核 × 2 线程） |
| 每插槽核心数 | 48 |
| 每核心线程数 | 2 |
| 插槽数 | 2 |
| L1d 缓存 | 4.5 MiB（96 个实例） |
| L1i 缓存 | 3 MiB（96 个实例） |
| L2 缓存 | 192 MiB（96 个实例） |
| L3 缓存 | 195 MiB（2 个实例） |
| NUMA 节点 | 2 |
| 主机 | SYS-421GE-TNRT（裸机） |
| AVX-512 | 支持 |

Platinum 8475B 结果采用相同的默认 `Makefile` 标志，包括与此微架构匹配的 `-mtune=sapphirerapids`。

E5-2666 v3 结果在 **Haswell-EP** 上测得，比参考 **Broadwell-EP** E5-2686 v4 早一代，缓存较小，并在 Xen 下启用 SMT。不同机器的绝对周期数不可直接比较；相对排序（哪个实现更快）仍有参考价值。

## 基准说明

以下表中的周期数均为**中位数**，而非平均值。

从本目录使用项目 `Makefile` 构建速度测试二进制（默认 `CFLAGS` 见下文）。修改标志后重新构建：

```sh
make clean && make speed
```

### 编译标志（默认 `Makefile`）

| 标志 | 作用 |
| --- | --- |
| `-O3` | 最高优化级别 |
| `-march=x86-64-v3` | 包含 AVX2、BMI1、BMI2、FMA 等的基准 ISA（不要求 AVX-512） |
| `-mtune=sapphirerapids` | 针对 Sapphire Rapids 调整指令调度 |
| `-mprefer-vector-width=256` | 优先采用 256 位 SIMD，而非更宽向量 |
| `-fomit-frame-pointer` | 省略帧指针（代码更小/更快） |
| `-fno-stack-protector` | 基准构建禁用栈保护 |
| `-DNDEBUG` | 禁用 `assert` 与其他调试检查 |

`Makefile` 中的等价片段：

```makefile
CFLAGS += -O3
CFLAGS += -march=x86-64-v3
CFLAGS += -mtune=sapphirerapids
CFLAGS += -mprefer-vector-width=256
CFLAGS += -fomit-frame-pointer -fno-stack-protector -DNDEBUG
```

在其余负载空闲的机器上，**一次只运行一个**速度测试二进制。并行运行多个基准（或在有负载时连续运行）会抬高周期数，无法代表正常性能。

Kyber 计时对 PKE 使用 `indcpa_keypair` / `indcpa_enc` / `indcpa_dec`，对 KEM 使用 `kyber_keypair` / `kyber_encaps` / `kyber_decaps`。比较周期数时，应以相同优化级别构建 Kyber 参考速度测试。

在 E5-2666 v3 机器上通过以下命令验证正确性：

```sh
./test/unit_tests_KEM256
./test/unit_tests_KEM512
cd ../kyber/ref && ./test/test_vectors1024
```

## RRLWR-128 与 Kyber512 对比

命令：

```sh
./test/test_speed_KEM128
cd ../kyber/ref && ./test/test_speed512
```

### E5-2686 v4 / Broadwell-EP（参考）

| 阶段 | RRLWR-128（周期中位数） | Kyber512（周期中位数） | 较快者 |
| --- | ---: | ---: | --- |
| PKE 密钥生成 | **78,872** | 83,969 | RRLWR-128 |
| PKE 加密 | **91,887** | 111,796 | RRLWR-128 |
| PKE 解密 | **13,555** | 38,003 | RRLWR-128 |
| KEM 密钥生成 | 98,732 | **98,689** | Kyber512 |
| KEM 封装 | **105,328** | 123,047 | RRLWR-128 |
| KEM 解封装 | **116,503** | 161,068 | RRLWR-128 |

### E5-2666 v3 / Haswell-EP

| 阶段 | RRLWR-128（周期中位数） | Kyber512（周期中位数） | 较快者 |
| --- | ---: | ---: | --- |
| PKE 密钥生成 | **67,677** | 84,168 | RRLWR-128 |
| PKE 加密 | **78,884** | 112,223 | RRLWR-128 |
| PKE 解密 | **11,604** | 36,823 | RRLWR-128 |
| KEM 密钥生成 | **84,899** | 99,036 | RRLWR-128 |
| KEM 封装 | **90,492** | 122,168 | RRLWR-128 |
| KEM 解封装 | **99,863** | 159,191 | RRLWR-128 |

### Xeon Platinum 8475B / Sapphire Rapids

| 阶段 | RRLWR-128（周期中位数） | Kyber512（周期中位数） | 较快者 |
| --- | ---: | ---: | --- |
| PKE 密钥生成 | 86,102 | **82,400** | Kyber512 |
| PKE 加密 | 102,536 | **100,510** | Kyber512 |
| PKE 解密 | **16,566** | 33,422 | RRLWR-128 |
| KEM 密钥生成 | 102,628 | **99,632** | Kyber512 |
| KEM 封装 | 113,434 | **110,344** | Kyber512 |
| KEM 解封装 | **127,620** | 143,712 | RRLWR-128 |

## RRLWR-256 与 Kyber1024 对比

命令：

```sh
./test/test_KEM256
./test/test_speed_KEM256
cd ../kyber/ref && ./test/test_speed1024
```

### E5-2686 v4 / Broadwell-EP（参考）

| 阶段 | RRLWR-256（周期中位数） | Kyber1024（周期中位数） | 较快者 |
| --- | ---: | ---: | --- |
| PKE 密钥生成 | **215,891** | 219,185 | RRLWR-256 |
| PKE 加密 | 260,097 | **258,425** | Kyber1024 |
| PKE 解密 | **45,286** | 63,337 | RRLWR-256 |
| KEM 密钥生成 | **243,355** | 255,353 | RRLWR-256 |
| KEM 封装 | 281,974 | **275,709** | Kyber1024 |
| KEM 解封装 | **325,312** | 352,585 | RRLWR-256 |

### E5-2666 v3 / Haswell-EP

| 阶段 | RRLWR-256（周期中位数） | Kyber1024（周期中位数） | 较快者 |
| --- | ---: | ---: | --- |
| PKE 密钥生成 | **185,648** | 222,948 | RRLWR-256 |
| PKE 加密 | **223,647** | 280,814 | RRLWR-256 |
| PKE 解密 | **38,814** | 60,425 | RRLWR-256 |
| KEM 密钥生成 | **208,785** | 260,612 | RRLWR-256 |
| KEM 封装 | **241,148** | 293,800 | RRLWR-256 |
| KEM 解封装 | **278,105** | 361,090 | RRLWR-256 |

### Xeon Platinum 8475B / Sapphire Rapids

| 阶段 | RRLWR-256（周期中位数） | Kyber1024（周期中位数） | 较快者 |
| --- | ---: | ---: | --- |
| PKE 密钥生成 | 246,322 | **209,232** | Kyber1024 |
| PKE 加密 | 299,974 | **234,806** | Kyber1024 |
| PKE 解密 | 54,362 | **52,606** | Kyber1024 |
| KEM 密钥生成 | 268,368 | **258,106** | Kyber1024 |
| KEM 封装 | 316,456 | **253,662** | Kyber1024 |
| KEM 解封装 | **263,000** | 314,104 | RRLWR-256 |

## RRLWR-512 独立测试

命令：

```sh
./test/test_speed_KEM512
```

### E5-2686 v4 / Broadwell-EP（参考）

| 阶段 | 周期中位数 |
| --- | ---: |
| poly_mul_toom4 | 2,297 |
| ring_mul 完整计算 | 669,822 |
| ring_mul_Awin 完整计算 | 668,172 |
| ring_mul 1 个系数 | 39,711 |
| ring_mul_Awin 1 个系数 | 39,226 |
| PKE 密钥生成 | 724,028 |
| PKE 加密 | 886,531 |
| PKE 解密 | 164,313 |
| KEM 密钥生成 | 765,312 |
| KEM 封装 | 926,005 |
| KEM 解封装 | 1,099,750 |

### E5-2666 v3 / Haswell-EP

| 阶段 | 周期中位数 |
| --- | ---: |
| poly_mul_toom4 | 1,995 |
| ring_mul 完整计算 | 571,846 |
| ring_mul_Awin 完整计算 | 580,771 |
| ring_mul 1 个系数 | 57,682 |
| ring_mul_Awin 1 个系数 | 53,278 |
| PKE 密钥生成 | 615,543 |
| PKE 加密 | 773,828 |
| PKE 解密 | 140,541 |
| KEM 密钥生成 | 650,622 |
| KEM 封装 | 801,115 |
| KEM 解封装 | 941,753 |

### Xeon Platinum 8475B / Sapphire Rapids

| 阶段 | 周期中位数 |
| --- | ---: |
| poly_mul_toom4 | 3,162 |
| ring_mul 完整计算 | 791,090 |
| ring_mul_Awin 完整计算 | 567,026 |
| ring_mul 1 个系数 | 36,484 |
| ring_mul_Awin 1 个系数 | 32,970 |
| PKE 密钥生成 | 588,826 |
| PKE 加密 | 727,604 |
| PKE 解密 | 138,780 |
| KEM 密钥生成 | 612,010 |
| KEM 封装 | 747,470 |
| KEM 解封装 | 887,086 |
