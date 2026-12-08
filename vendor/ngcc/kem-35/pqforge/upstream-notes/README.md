# Scloud+ 最小实现

[English](README-en.md)

此分支是 Scloud+ KEM 的紧凑实现包，使用单一的公开矩阵字节格式，仅保留参考与优化两个实现层。

## 布局

```text
Implementations/
  Reference_Implementation/Scloudplus-{128,192,256,384,512}/kem/
  Optimized_Implementation/Scloudplus-{128,192,256,384,512}/kem/
  _shared/
Self_Evaluation/
Test_Vectors/
```

全部具体构建使用相同的公开矩阵表示；历史算法名称和 KAT 文件名保留 `packed10` 标签，以兼容早期提交材料。

## 构建

参考实现示例：

```sh
cmake -S Implementations/Reference_Implementation/Scloudplus-256/kem \
      -B build/ref-256-sm3 \
      -DCMAKE_BUILD_TYPE=Release \
      -DSCLOUDPLUS_FAMILY=SM3
cmake --build build/ref-256-sm3
./build/ref-256-sm3/test_scloudplus
```

x86_64 优化实现示例：

```sh
cmake -S Implementations/Optimized_Implementation/Scloudplus-512/kem \
      -B build/opt-512-shake \
      -DCMAKE_BUILD_TYPE=Release \
      -DSCLOUDPLUS_FAMILY=SHAKE
cmake --build build/opt-512-shake
./build/opt-512-shake/test_scloudplus
```

AArch64 优化实现示例：

```sh
cmake -S Implementations/Optimized_Implementation/Scloudplus-512/kem \
      -B build/opt-512-aes \
      -DCMAKE_BUILD_TYPE=Release \
      -DSCLOUDPLUS_FAMILY=AES
cmake --build build/opt-512-aes
./build/opt-512-aes/test_scloudplus
```

## CMake 选项

- `SCLOUDPLUS_FAMILY`：`AES`、`SHAKE` 或 `SM3`，默认为 `AES`。
- `SCLOUDPLUS_BACKEND`：仅用于优化实现层，可选 `AUTO`、`AVX2` 或 `NEON`，默认为 `AUTO`。

参考实现层始终使用可移植的参考后端。优化实现层中，`AUTO` 在 x86_64/AMD64 上选择 `AVX2`，在 AArch64/ARM64 上选择 `NEON`。需要专门测试某个后端时，显式设置 `SCLOUDPLUS_BACKEND`。公开矩阵格式固定，不作为用户选项。

## 直接使用编译器

CMake 提供便捷的构建包装。每个 `kem/` 目录都包含已纳入版本库的级别专用 `parameters.h`；共享的 `scloudplus_param_common.h` 头文件根据编译器定义派生依赖家族/后端的常量。嵌入式项目或 Makefile 可通过传入家族/后端宏直接编译相同源码。例如，可按以下方式编译可移植的 AES-128 正确性测试：

```sh
cc -std=c99 -O2 \
  -DSCLOUDPLUS_FAMILY_AES -DSCLOUDPLUS_TIER_REFERENCE \
  -DSCLOUDPLUS_REF_FAMILY_AES \
  -I Implementations/Reference_Implementation/Scloudplus-128/kem \
  -I Implementations/_shared/scloudplus_core/include \
  -I Implementations/_shared/api_pkc \
  Implementations/_shared/scloudplus_core/common/aes_reference.c \
  Implementations/_shared/scloudplus_core/common/encode.c \
  Implementations/_shared/scloudplus_core/common/hash_aes_shake.c \
  Implementations/_shared/scloudplus_core/common/kem.c \
  Implementations/_shared/scloudplus_core/ref/matrix_reference.c \
  Implementations/_shared/scloudplus_core/common/pack.c \
  Implementations/_shared/scloudplus_core/common/pke.c \
  Implementations/_shared/scloudplus_core/common/random.c \
  Implementations/_shared/scloudplus_core/common/sample.c \
  Implementations/_shared/scloudplus_core/common/util.c \
  Implementations/Reference_Implementation/Scloudplus-128/kem/KEM_AlgorithmInstance.c \
  Self_Evaluation/tests/test_scloudplus.c \
  -o test_scloudplus
```

## 目标

每个 `kem/` 入口构建以下目标：

- `test_scloudplus`：正确性测试。
- `kem_loop_scloudplus`：重复 KEM 循环冒烟测试。
- `tamper_scloudplus`：密文篡改与隐式拒绝测试。
- `kat_kem_scloudplus`：确定性 KAT 生成器。
- `verify_kat_kem`：确定性 KAT 重放验证器。
- `bench_scloudplus`：本地基准入口。
- `scloudplus_kem`：共享 KEM 库。

标准 KAT 文件存放于 `Test_Vectors/`。
