# Scloud+ 参考实现层

[English](README-en.md)

此层包含五个安全级别入口：`Scloudplus-128`、`Scloudplus-192`、`Scloudplus-256`、`Scloudplus-384` 和 `Scloudplus-512`。

每个级别有一个 `kem/` 构建入口，以及该级别专用的 `kem/parameters.h`。公开矩阵的字节格式固定，不作为构建选项。

参考实现层使用可移植的 REF 后端。
