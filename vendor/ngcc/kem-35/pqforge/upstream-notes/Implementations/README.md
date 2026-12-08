# Scloud+ 实现

[English](README-en.md)

此目录包含提交的紧凑 Scloud+ 实现布局。

其中包含用于所提交 KEM 实例的可移植参考实现层，以及 AVX2/NEON 优化实现层。

```text
Reference_Implementation/   portable Reference tier
Optimized_Implementation/   AVX2 or NEON Optimized tier
_shared/                    shared API_PKC facade and algorithm kernels
```

每个安全级别在 `{Reference_Implementation,Optimized_Implementation}/Scloudplus-*/kem/` 下有一个构建入口。叶目录仅包含构建文件和级别专用的 `parameters.h`。共享代码包含 `scloudplus_param_common.h`，通过构建入口的包含路径导入叶目录中的 `parameters.h`。

`parameters.h` 仅包含由安全级别固定的常量：维度、采样器参数、消息编码参数、字节长度和 API 大小。密码原语家族与后端由 CMake 编译定义指定，也可通过提供相同定义的 Makefile 或嵌入式构建指定。

## 构建选项

通过 `SCLOUDPLUS_FAMILY` 选择密码原语家族；省略时默认为 `AES`。

- 参考实现层：后端固定为 `REF`。
- 优化实现层：`SCLOUDPLUS_BACKEND=AUTO` 在 x86_64/AMD64 上选择 `AVX2`，在 AArch64/ARM64 上选择 `NEON`。显式测试后端时，传入 `SCLOUDPLUS_BACKEND=AVX2` 或 `SCLOUDPLUS_BACKEND=NEON`。

本次提交的公开矩阵字节格式固定为 packed10，不作为构建选项。

示例：

```sh
cmake -S Reference_Implementation/Scloudplus-128/kem \
      -B build/ref128-aes \
      -DCMAKE_BUILD_TYPE=Release \
      -DSCLOUDPLUS_FAMILY=AES
cmake --build build/ref128-aes
./build/ref128-aes/test_scloudplus
```

各叶目录 CMake 入口提供以下公开目标：

- `test_scloudplus`
- `kem_loop_scloudplus`
- `tamper_scloudplus`
- `kat_kem_scloudplus`
- `verify_kat_kem`
- `bench_scloudplus`
- `scloudplus_kem`

AArch64 SM3 优化构建要求编译器支持 `neon/sm3_aarch64.c` 使用的 ARM SM3/SM4 内建函数。优化 CMake 入口在非 Darwin 的 AArch64 构建中传入 `-march=armv8.2-a+sm4`，这是兼容 GCC 10 的 SM3/SM4 内建函数头文件所需的最小目标特性集。Darwin arm64 构建使用 `neon/sm3_aarch64.c` 中的回退路径，因为 Apple clang 不提供相同的内建函数接口。
