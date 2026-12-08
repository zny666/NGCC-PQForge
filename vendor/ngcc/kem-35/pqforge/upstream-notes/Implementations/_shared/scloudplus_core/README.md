# Scloud+ 核心

[English](README-en.md)

共享的 Scloud+ KEM 实现代码。

- `common/`：平台无关的 KEM/PKE 流程、采样、编码、哈希适配、随机输入和工具代码。不包含矩阵内核、序列化后端、AES/SM3 原语后端、SIMD 代码或测试驱动。
- `ref/`：可移植的参考/标量后端，用于参考 AES/SHAKE/SM3 构建；优化构建仅在未选择 SIMD 序列化后端时使用它。
- `avx2/`：x86 专用优化模块，包括 `aes_aesni.c`、AVX2 矩阵内核、SHAKE128x4 包装器和 AVX2 SM3 辅助代码。`keccak4x/` 子目录是 SHAKE128x4 包装器使用的第三方 Keccak Code Package 支持代码。
- `neon/`：AArch64 NEON/ARM-Crypto 优化模块，包括 `aes_armcrypto.c`、`sm3_aarch64.c`、NEON 矩阵内核和 NEON 序列化。
- `include/`：跨模块使用的公开核心接口。后端局部的辅助头文件位于各后端目录内。

每个叶目录 `kem/` 入口都提供已纳入版本库的 `parameters.h`，仅包含该安全级别固定的常量。共享代码包含 `include/scloudplus_param_common.h`，通过构建入口的包含路径导入叶目录的 `parameters.h`，再添加家族/后端选择宏。此分支的公开矩阵字节格式固定，因此没有独立的 A 格式构建选项。内部头文件直接从 `include/` 包含，不经过生成或复制。

核心目录不包含测试驱动。正确性测试和基准程序位于 `Self_Evaluation/`。

参考 AES 与 SM3 构建使用明确命名的可移植源码 `ref/aes_reference.c` 和 `ref/sm3_reference.c`。优化 AES 与 SM3 构建使用以后端命名的源码，例如 `avx2/aes_aesni.c`、`avx2/sm3_avx2.c`、`neon/aes_armcrypto.c` 和 `neon/sm3_aarch64.c`。

## 源码职责

共享核心按职责划分，具体参数集复用相应模块。

消息的 label/delabel 与 MsgEnc/MsgDec 统一使用 `common/encode.c`，参考、AVX2 和 NEON 构建均如此。后端目录应优化矩阵生成/乘积、AES/SM3/SHAKE 辅助代码、序列化或行解包，并维持统一的编解码语义。

| 路径 | 职责 |
| --- | --- |
| `common/kem.c`, `common/pke.c` | 与家族无关的 KEM 和 PKE 控制流程。 |
| `common/encode.c` | 参考及优化构建共享的 BW/RBW label、delabel、消息编码及整数 BDD 解码。 |
| `common/sample.c` | 所有构建共享的短噪声采样。 |
| `common/hash_aes_shake.c` | AES/SHAKE F/G/H/K 适配器及 Keccak/SHAKE 实现。 |
| `common/hash_sm3_portable.c` | 参考 SM3 和 AArch64 SM3 构建使用的可移植 SM3 F/G/H/K 适配器。 |
| `common/aes.h`, `common/sm3_backend.h`, `common/modarith.h` | ref/AVX2/NEON 源码共享的后端内部原语与算术接口。 |
| `ref/pack_reference.c` | 标量公钥、密文和短私钥序列化。 |
| `ref/aes_reference.c` | 参考 AES 构建的可移植 AES-128 CTR 后端。 |
| `ref/sm3_reference.c` | 参考 SM3 构建的可移植 ICCS/NGCC auxfunc SM3 后端。 |
| `ref/matrix_reference.c` | 所有参考家族使用的可移植 packed10 公开矩阵生成及矩阵乘积。 |
| `avx2/aes_aesni.c` | 优化 AES AVX2 构建的 AES-NI AES-128 CTR 后端。 |
| `avx2/avx2_util.h`, `avx2/fips202x4.h` | 后端局部的 AVX2 辅助声明。 |
| `avx2/matrix_avx2.c` | AES/SHAKE/SM3 优化构建的 AVX2 packed10 矩阵后端。 |
| `avx2/fips202x4.c` | AVX2 SHAKE 矩阵后端使用的 Scloud+ SHAKE128x4 包装器。 |
| `avx2/hash_sm3_avx2.c`, `avx2/sm3_avx2.c` | 优化 SM3 哈希分派及 AVX2 pseudo-XOF 辅助代码。 |
| `avx2/keccak4x/` | 仅由 `avx2/fips202x4.c` 使用的第三方 Keccak Code Package 文件。 |
| `neon/aes_armcrypto.c` | 优化 AES NEON 构建的 ARM Crypto AES-128 CTR 后端。 |
| `neon/pack_neon.c` | NEON 公钥、密文及短私钥序列化。 |
| `neon/matrix_neon.c`, `neon/matrix_neon_internal.h` | NEON packed10 矩阵后端及共享的 NEON 行/解包辅助代码。 |
| `neon/sample_neon.c` | AArch64 优化构建使用的 NEON BD6/BD12 拒绝采样辅助代码。 |
| `neon/sm3_aarch64.c` | AArch64 SM3 后端：可用时使用 SM3 密码指令；对于 macOS 等未开放这些指令的系统，使用文件内的标量回退。 |
