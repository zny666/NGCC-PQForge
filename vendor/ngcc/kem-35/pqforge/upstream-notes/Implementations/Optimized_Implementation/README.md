# Scloud+ 优化实现层

[English](README-en.md)

此层包含五个安全级别入口：`Scloudplus-128`、`Scloudplus-192`、`Scloudplus-256`、`Scloudplus-384` 和 `Scloudplus-512`。

每个级别有一个 `kem/` 构建入口，以及该级别专用的 `kem/parameters.h`。公开矩阵的字节格式固定，不作为构建选项。

优化实现层在 x86_64 上支持 `SCLOUDPLUS_BACKEND=AVX2`，在 AArch64 上支持 `SCLOUDPLUS_BACKEND=NEON`。默认的 `SCLOUDPLUS_BACKEND=AUTO` 根据目标架构选择后端。
