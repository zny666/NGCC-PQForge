# PQForge

**A post-quantum cryptography library for multi-architecture optimization and application integration.**

PQForge（后量子工坊）面向 NGCC 后量子候选方案，规划提供统一 C API、标量 / AVX2 / NEON / RVV 实现、OpenSSL Provider，以及功能验证和可复现性能测试。

**当前状态：顶层设计阶段。仓库尚未提供密码算法实现、可运行命令行或 OpenSSL Provider。**下面列出的能力与范围均为规划。

## 设计

项目由三个共享算法实现的交付物组成：

| 交付物 | 名称 | 用途 |
|---|---|---|
| 核心密码库 | `libpqforge` | C/C++ 集成及其他语言绑定 |
| 命令行 | `pqforge` | 算法查询、密钥操作、验证、性能测试 |
| OpenSSL Provider | `pqforge` | 通过 OpenSSL 3.x EVP 使用算法 |

C API 前缀为 `pqf_`，对象类型前缀为 `PQF_`，CMake target 规划为 `PQForge::Crypto`。

完整架构、接口契约、后端选择与评测方法见 [顶层设计](docs/architecture.md)。

## 首批范围

首批计划接入 **Scloud+ 和 MAMBA-Frost**，先建立标量基线和验证系统，再逐项实现 AVX2、NEON、RVV 优化及 OpenSSL 集成。

算法、规范修订、参数集和 AES / SHAKE 等规范变体共同确定算法身份；执行后端单独选择。同一算法身份的密钥和字节格式保持跨后端兼容。

## 验证与性能

规划包含上游 KAT、后端差分、API 边界与并发验证、实现质量检查，以及 native API 与 OpenSSL EVP 之间的互操作验证。

性能结果分别记录完整 native API、完整 EVP API和阶段内核的测量范围，并保留算法身份、上游版本、实际后端、CPU、编译参数与原始样本。

## 路线

1. 核心对象、算法身份、两算法标量基线、KAT 和命令行基准。
2. AVX2 / NEON 优化及同机基线对照。
3. 可变向量长度的 RVV 实现与目标硬件实测。
4. OpenSSL KEYMGMT / KEM Provider 与 EVP 基准。
5. 更多 NGCC 方案、语言绑定和应用示例。

## 许可证

本项目自有内容采用 [Apache License 2.0](LICENSE)。后续引入的第三方代码保留其原始许可证和版权声明，逐项记录来源、版本及授权范围。
