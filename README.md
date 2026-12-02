# PQForge

**A post-quantum cryptography library for multi-architecture optimization and application integration.**

PQForge（后量子工坊）面向 NGCC 后量子候选方案，提供统一 C API、标量 / AVX2 / NEON 后端、OpenSSL Provider，以及功能验证和可复现性能测试；RVV 在后续路线中。

**当前状态：0.2.0 开发版，核心库、命令行与 OpenSSL KEYMGMT/KEM Provider 已实现。**已接入 Scloud+ 的五组 AES 参数（scalar / NEON / AVX2）和 MAMBA-Frost 的五组 API_PKC AES 参数（scalar），提供算法/后端选择、密钥生成与 raw 导入导出、KEM、原生/EVP 测试和 JSON 性能采样。

当前按 **NGCC 官网展示的全部 119 个候选**开展整体修复：41 个 KEM、34 个签名、9 个密钥交换、35 个哈希。585 个本机 ARM64 模块全部编译通过，当前逐参数统一验证正在进行。CTL 三参数已完成本机移植；Tins 已补入，三个参数的正常流程、原始 KAT 和针对性异常输入检查通过。Phoenix 四个参数仍受限，完整修复与验证尚未闭环。本轮提供 `pqf_ngcc_*` C API 与 `pqforge ngcc` 命令，采用参考实现，未新增内核优化；OpenSSL Provider 当前注册 Scloud+/Frost。阶段记录见 [第三轮修复](docs/ngcc-remediation-stage3-20261202.md)，既有 [验证清单](metadata/ngcc/verification.tsv)保留其原测量范围。

构建命令见 [构建与验证](docs/build.md)，调用方式见 [C 示例](examples/kem.c) 与 [仅链接 OpenSSL 的 EVP 示例](examples/evp.c)。当前验证结果与 native/EVP 性能对照见 [0.2 框架报告](docs/verification-20261202.md)，首版结果保留在 [历史报告](docs/verification-20261201.md)。

对象生命周期、raw 密钥格式和失败语义见 [C API 契约](docs/api.md)。
Provider 参数与加载方式见 [OpenSSL 集成](docs/provider.md)。

## 设计

项目由三个共享算法实现的交付物组成：

| 交付物 | 名称 | 用途 |
|---|---|---|
| 核心密码库 | `libpqforge` | C/C++ 集成及其他语言绑定 |
| 命令行 | `pqforge` | 算法查询、密钥操作、验证、性能测试 |
| OpenSSL Provider | `pqforge` | 通过 OpenSSL 3.x EVP 使用算法 |

C API 前缀为 `pqf_`，对象类型前缀为 `PQF_`，已安装的 CMake target 为 `PQForge::Crypto`。

完整架构、接口契约、后端选择与评测方法见 [顶层设计](docs/architecture.md)。

## 首批范围

首批已接入 **Scloud+ 和 MAMBA-Frost**。Scloud+ 向量路径沿用固定上游内核；Frost 先提供参考算术基线，API_PKC 的 SM3 扩展由本库适配 OpenSSL。下一步开展自研内核优化与阶段性能归因。

算法、规范修订、参数集和 AES / SHAKE 等规范变体共同确定算法身份；执行后端单独选择。同一算法身份的密钥和字节格式保持跨后端兼容。

## 验证与性能

现有验证覆盖上游 KAT、后端差分、API 边界、隐式拒绝、随机源失败、生命周期、并发、sanitizer，以及 native/EVP 双向密钥与操作互操作。

`pqforge speed --api native|evp` 分别记录完整 native/EVP API，保留算法身份、上游版本、实际后端、CPU、编译参数、环境标签与原始样本。`tools/benchmark.py` 批量采集本机可执行实例，并输出 JSON 与 CSV。

## 路线

1. 核心对象、算法身份、两算法标量基线、KAT 和命令行基准。
2. AVX2 / NEON 优化及同机基线对照。
3. 可变向量长度的 RVV 实现与目标硬件实测。
4. OpenSSL KEYMGMT / KEM Provider 与 EVP 基准（已完成首版），后续增加文件编码与应用集成。
5. 全 NGCC 候选参考接入（已完成每候选至少一参数的流程验证），后续补齐全部参数/KAT、Provider 注册、语言绑定和应用示例。

## 许可证

本项目自有内容采用 [Apache License 2.0](LICENSE)。算法源码通过外部固定 checkout 编译，第三方源码不随本仓库分发；来源和授权状态见 [Scloud+ 元数据](metadata/scloudplus.json) 与 [Frost 元数据](metadata/frost.json)。
