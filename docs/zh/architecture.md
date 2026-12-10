# 当前架构

[English](../en/architecture.md) · [文档目录](../README.md)

PQForge 由核心 C 库、OpenSSL Provider、CLI、候选模块，以及验证、时间与内存测评工具组成。候选源码以 `vendor/ngcc/` 为公共基线，架构目录保存独立优化覆盖。具体能力以当前构建选择和公开头文件为准。

## 两类调用路径

原生 KEM 路径通过 [`crypto.h`](../../include/pqforge/crypto.h) 提供上下文、算法选择、只读密钥和独立操作上下文，目前接入 Scloud+ 与 MAMBA-Frost。Provider 和原生 CLI 复用这套核心实现，见 [API](api.md) 和 [Provider](provider.md)。

通用模块路径通过 [`ngcc.h`](../../include/pqforge/ngcc.h) 加载候选动态库，统一调用 KEM、签名、KEX 和哈希。reference 与 asm 模块使用同一接口，模块元数据记录实际后端。加载与调用规则见 [NGCC](ngcc.md)。

完整算法身份包含修订、参数与规范变体；后端是同一算法的执行实现。更换后端须保持规定输入输出与随机流语义；改变算法、原语实例化或线格式时使用独立身份。

## 源码与构建组织

```text
include/pqforge/             公共 C 接口
src/core/                   对象、注册表、调度、内存与错误
vendor/ngcc/                候选基线、参数、KAT 与适配代码
vendor/ngcc-opt-aarch64/     AArch64 优化覆盖
vendor/ngcc-opt-x86_64/      x86_64 优化实现
vendor/ngcc-opt-rva23/       RVA23 优化覆盖
integrations/openssl/       OpenSSL Provider
tools/                      CLI、构建、验证与采样
tests/results/              功能及源码交付记录
benchmarks/                 参考和优化的时间、内存、尺寸、环境与算法说明
docs/zh/、docs/en/          中英文使用文档
```

CMake 根据候选、参数和后端生成注册表、Provider 列表、测试与安装清单。原生适配后端使用私有动态库隔离上游符号；通用 reference/asm 模块保留各候选目录结构，分别构建和安装。来源摘要、模块摘要及选择记录用于核对实际调用对象，见 [构建](build.md)。

AArch64 的 NEON/AES、x86_64 的 AVX2/AES-NI、RVA23 的 RVV/密码扩展分别声明能力要求。RVA23 已有实际实现，K3 实测平台属于 RVA23U64 子集；构建和发布时核对实际 ISA 字符串、扩展版本及所需指令支持。

## 验证与性能边界

对象所有权、缓冲区容量、隐式拒绝、随机源和错误行为由公开接口约定。原生对象采用引用计数；通用模块句柄隔离 DRNG 状态，保护上游可变全局数据。

功能验证记录正常流程、异常输入和适用 KAT；性能记录实际 API、后端、输入规模、计时器、样本和构建对象。组件收益、完整流程收益与跨平台分布分别解释。验证收据绑定测试时的源码与模块摘要，详见 [NGCC](ngcc.md) 和 [性能采集](performance-collection.md)。

当前提供 raw 密钥格式。自描述密钥容器、PEM/DER/PKCS#8、语言绑定、签名 Provider 与 TLS 组协商尚未提供。自有代码使用 Apache-2.0；上游许可按来源清单和各候选声明保留。


## 时间、内存与尺寸数据

时间基准按参考实现和目标架构存放。内存数据沿用这套实现层级：
`benchmarks/ngcc/memory/<target>/` 保存参考模块、操作、尺寸及样本，
`benchmarks/ngcc-opt-<target>/memory/` 保存优化侧样本和两侧合并对比。
当前 AArch64 数据的入口为 [合并大表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)，
采集方法与可重建数据流见 [内存说明](memory-collection.md)。
