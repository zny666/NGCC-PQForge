框架与接口验证
==============

OpenSSL Provider 支持可加载模块、native/EVP 双向互操作、操作级后端选择、安装后的独立应用示例、pkg-config 与可裁剪参数构建。

本页记录 Scloud+/Frost 的 Provider 功能验证，性能交付以 [性能目录](../benchmarks/README.md)为入口。Provider 当前注册两类算法，其他候选通过 `pqf_ngcc_*` 参考接口参与全量测量。

**本轮交付**

| 能力 | 已实现行为 |
|---|---|
| Provider | OpenSSL 3 KEYMGMT/KEM；算法列表随核心构建参数生成 |
| 密钥 | EVP 生成、raw 导入导出、匹配和复制；公私钥同时导入时检查一致性 |
| KEM | EVP 封装/解封装、长度查询、容量/长度检查、隐式拒绝 |
| 后端 | 生成和操作参数指定后端；查询实际后端；设置失败保留原操作 |
| 生命周期 | 核心只读密钥显式引用；EVP 操作/复制上下文保留所需对象 |
| 随机源 | Provider 子上下文使用宿主随机服务；服务不可用时明确失败 |
| CLI | `test/speed --api native|evp`；拒绝未知/重复选项与缺少值 |
| 集成 | CMake target、pkg-config、相对 RPATH、仅链接 OpenSSL 的 EVP 示例 |
| 参数裁剪 | 测试和 CLI 默认算法来自注册表；可只构建256参数与标量后端 |

完整构建仍为 Scloud+ 五参数的 scalar/NEON 或 scalar/AVX2，以及 Frost 五参数的 API_PKC 标量路径。完整 Provider 枚举10个算法身份，ARM 上有15个可执行算法/后端实例。

**实际执行的测试**

| 环境 | 验证范围 | 结果 |
|---|---|---|
| M4 Pro arm64 / OpenSSL 3.6.5 | Release，两算法全部参数与本机后端 | CTest 14/14通过 |
| M4 Pro arm64 / OpenSSL 3.6.5 | Debug，ASan+UBSan，128参数 | CTest 6/6通过 |
| x86_64 Ubuntu24.04 QEMU TCG / OpenSSL 3.0.13 | Release，128参数，scalar/AVX2及Frost | CTest 6/6通过 |
| M4 Pro，256参数，SIMD关闭，省略Frost | Release，单算法/单参数构建与Provider | CTest 5/5通过 |
| ARM与x86独立安装前缀 | 外部EVP应用、安装后的CLI及Provider加载 | 两算法均通过 |
| ARM安装包 | pkg-config元数据查询 | 头文件与库路径解析通过 |

完整14项为 Provider 互操作、EVP CLI、CLI错误选项、统一API，以及两算法各五参数KAT。Provider测试逐个覆盖ARM的15个可执行实例：native密钥导入EVP、EVP密钥导入native、两入口双向封装/解封装、raw尺寸与字节、公开导出范围、长度查询、短缓冲区、短密文、无效密文替代秘密、复制密钥/操作上下文及后端参数错误。

两算法还分别执行四线程共享密钥测试，操作上下文彼此独立。先创建操作，再释放用户的Provider与密钥句柄，已有操作仍可完成调用；default Provider保持加载以提供线程随机服务。宿主仅加载null和pqforge、缺少随机服务时，密钥生成失败，证明Provider使用配置的宿主随机入口。

外部 `examples/evp.c` 只链接OpenSSL。macOS的动态依赖核对显示libcrypto与系统库，不直接链接libpqforge；核心库由Provider引入。Provider安装在 `lib/ossl-modules`，通过相对RPATH查找同一安装包中的核心库。GitHub Actions已增加安装后EVP应用与CLI检查，上表是本地实际执行证据。

**完整候选性能对比**

性能数据覆盖全部 119 个候选、619 个参数/后端/接口条目，包含 KEM、签名、密钥交换和哈希。全部参考参数见 [AArch64 参考表](../benchmarks/ngcc/aarch64/COMPARISON.md)及 [CSV](../benchmarks/ngcc/aarch64/comparison.csv)；Scloud+ SIMD 与同接口 scalar 对照见 [AArch64 优化表](../benchmarks/ngcc-opt-aarch64/COMPARISON.md)。表中均值和中位数分别保留，确认后的样本直接覆盖对应条目；测量环境、接口范围、统计精度和原始样本见 [采集说明](performance-collection.md)及 [数据目录](../benchmarks/README.md)。

原先仅有 Scloud+/Frost 的局部性能表保存在本地历史归档，当前性能入口使用完整候选对比表。不同入口的差值仍受编译配置、随机源、系统负载和调频影响，不直接解释成固定 Provider 开销。

**保留的后续工作**

Frost参考软件AES仍按参数实例串行保护；专用SIMD、RVV、阶段热点与周期测量、语言绑定、PEM/DER/PKCS#8与自描述密钥文件容器尚待实现。私钥导入完成格式、系数与哈希检查，完整私钥代数关系校验尚未实现，EVP完整私钥检查明确返回失败。上游侧信道加固与完整分配失败注入仍属后续工程范围。
