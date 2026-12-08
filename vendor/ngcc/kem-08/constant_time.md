# 常数时间审查：BW-KEM

[English](constant_time-en.md)

长期 CPA 密钥、解密得到的预密钥、回退秘密和共享秘密均为秘密数据。密文、公钥和公开矩阵种子是公开数据。这里追踪 BW_KEM_C128 参考路径；其他参数目录采用相同的包装器模式。

`kem.c:155-170` 执行解密、重加密，调用 `verify`，并通过 `cmov` 选择结果。`verify.c:16-25,40-59` 累积全部密文差异，并用掩码选择秘密，不进行短路。`indcpa.c:124-145` 的拒绝采样器展开公开矩阵种子，因此该路径不泄漏 KEM 秘密。不过，`indcpa.c:321-331` 计算 `mp = v - sᵀu` 并将其传给 `poly_tomsg`；`poly.c:174-193` 根据每个中心化系数的符号分支。GCC `-O2` 在 `bwkem128_poly_tomsg` 中保留 `jns`。这是已经为 AFS-KEX C128 登记为 `kex-02-2` 的相同代码模式。固定的公开除数不自动保证安全：分子可能由秘密派生，尺寸优化构建可能生成硬件除法。

AVX2 目录使用不同代码译码相同的 `mp`。`Optimized_Implementation/resource-optimized/BW_KEM_C256_AVX2/BWcoding.c:9-25`（`extract_masked_bits_u64`；该文件在 `BW_KEM_C512_AVX2` 中逐字节相同）每轮循环检查解码字的一个比特，从 `indcpa_dec` 经 `poly_tomsg`（`poly.c:204`、`decode_bw32`）到达。`performance-optimized/BW_KEM_C128_AVX2` 和 `resource-optimized/BW_KEM_C128_AVX2` 的 `BWcoding.c:75`（逐字节相同的文件）在 `bwkem128_decode_d8_core_avx2` 中根据四个硬判决的奇偶性分支。使用提交 Makefile 的选项构建（GCC 15.2.0；资源优化 `-Os -march=x86-64 -mavx2 -flto`，性能优化 `-O3 -march=x86-64 -mavx2 -mtune=native -flto`）后，链接的 `kat_kem` 二进制为前者保留 `test`/`je` 指令对，为后者保留 `popcnt`，随后检查低位并执行 `je`（`kem-08-2`）。性能优化的 C256/C512 `BWcoding.c` 在 CPU 报告 BMI2 时使用 `_pext_u64`，否则使用相同的比特循环。每个目录的包装器 `KEM_AlgorithmInstance.c:kem_dec` 在 FO 比较失败时返回 `KEM_API_DECAP_FAILURE`（`kem-08-3`）。

状态：源码和汇编均确认依赖秘密的分支（`kem-08-1`）；尚未建立计时预言机或密钥恢复。这不是编译器／CPU 常数时间认证；其他参数集和传递调用的运算尚未穷尽证明。

尺寸优化构建线索：GCC `-Os` 在 C128 的 `polyvec_compress`（`polyvec.c:57`）、C256/C512 的 `polyvec_compress`（`:27`）和 C512 的 `poly_compress`（`poly.c:75`）中生成除法。FO 重加密可能向这些位置提供秘密派生值。由于缺少计时或密钥恢复论证，未将此提升为独立利用发现。
