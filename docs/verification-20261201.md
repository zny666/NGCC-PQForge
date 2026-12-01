PQForge 首版验证与 ARM 性能
==========================

日期：2026-12-01。本轮交付统一 C API、安装后的 CMake 集成、CLI、KAT 与性能采样工具。Scloud+ 接入五组 NGCC AES 参数的标量和 NEON/AVX2；MAMBA-Frost 接入五组 API_PKC AES 参数的标量路径。实现仍为开发版 `0.1.0-dev`。

**已执行的验证**

| 环境 | 配置与范围 | 结果 |
|---|---|---|
| Apple M4 Pro / macOS arm64 | Release，五参数，Scloud+ scalar/NEON，Frost scalar | CTest 11/11 通过 |
| Apple M4 Pro / macOS arm64 | Debug，ASan + UBSan，128 参数，两算法及可执行后端 | CTest 3/3 通过 |
| Colima Ubuntu 24.04 / x86_64 QEMU TCG | GCC Release，128 参数，Scloud+ scalar/AVX2，Frost scalar | CTest 3/3 通过 |
| macOS 安装包 | 安装到独立前缀，以 `find_package` 编译外部 C 示例 | 两算法通过，Scloud+ 自动选择 NEON |
| x86 VM 安装包 | 同上，以 Ninja 构建外部 C 示例 | 两算法通过，Scloud+ 自动选择 AVX2 |

ARM 的 11 项分别为统一 API 测试、Scloud+ 五参数 KAT、Frost 五参数 KAT。统一 API 检查正常封装/解封装、隐式拒绝的确定性与替代秘密、raw 导入/导出、容量/重叠/长度检查、跨身份密钥拒绝、对象引用生命周期、确定性随机流的后端差分、随机源失败与输出擦除、非法私钥编码和四线程调用。

Scloud+ 每参数集重放固定上游的 10 组向量，公钥、私钥、密文和秘密逐字节比较；ARM 两后端共验证 100 组，x86 的 128 参数两后端共验证 20 组。Frost 上游仓库分发 KAT 摘要清单，本库重建每参数集 10 组完整记录并按上游规则计算规范化 SHA-256，ARM 五参数的全部摘要匹配，x86 的 128 参数摘要匹配。摘要清单来自固定上游，而非本库自行生成的预期值。

GitHub Actions 已加入 Linux x86/ARM 的 Release、sanitizer 与安装集成流程；上表是本轮本地实际执行结果。128 之外的 sanitizer 和 x86 参数测试尚未执行。

**本轮处理的实现问题**

Frost 提交包中的 `shake128/256` 是 API_PKC 的 SM3 pseudoXOF 适配，完整身份使用 `mamba-frost-ngcc2026-{level}-aes-apipkc`。本库用 OpenSSL SM3 实现字节对齐的计数器扩展，兼容性已通过固定 KAT 摘要验证；与原生 SHAKE 版本分别标识。

Frost 参考软件 AES 使用全局状态指针，并发调用原路径会出现结果错误。本库按参数实例串行保护算法操作，四线程测试已通过。该参考路径暂时不能通过并发调用提升同一参数集的吞吐。

Frost 原参考路径在封装/解封装的线程栈上分配 `N×N` 的 16 位矩阵，128 参数已超过 macOS 工作线程的可用默认栈。所有参数改用上游已有的逐行计算配置；完整矩阵的该处栈占用变为一行，五参数 KAT 与 128 参数 sanitizer 均通过。密钥生成保留堆上的完整矩阵。

Scloud+ 私钥 ShortPack 合法值为 `0b00`、`0b01`、`0b11`；格式校验拒绝 `0b10`。上游算法源码保留为外部固定 checkout，仓库内只提交本库自有适配层、测试、元数据和报告。

**ARM 完整 API 性能**

CPU 为 Apple M4 Pro，Apple LLVM 21.0.0，Release `-O3 -DNDEBUG`，OpenSSL 3.6.5。标量算法禁用编译器向量化；Scloud+ NEON 使用上游 ARM 密码与矩阵内核，额外编译参数为 `-march=armv8-a+crypto`。单线程、未绑核，每实例 30 次采样，采样前做一轮完整暖机与验证。性能采集在上述并行构建/测试结束后独立执行。

下表为平均时间，单位 **µs**。原始纳秒样本、均值、中位数、P95、标准差、上游 commit、CPU/编译信息和本库源文件 SHA-256 保存在 [JSON](../benchmarks/results/20261201-arm64.json) 与 [CSV](../benchmarks/results/20261201-arm64.csv)。

| 算法参数 | 后端 | KeyGen | Encaps | Decaps |
|---|---|---:|---:|---:|
| Scloud+ 128 AES | scalar | 2595.93 | 2621.43 | 2612.53 |
| Scloud+ 128 AES | neon | 98.63 | 99.63 | 83.70 |
| Scloud+ 192 AES | scalar | 5387.73 | 5672.53 | 5645.77 |
| Scloud+ 192 AES | neon | 214.77 | 216.90 | 220.50 |
| Scloud+ 256 AES | scalar | 11022.63 | 11455.20 | 11455.77 |
| Scloud+ 256 AES | neon | 469.40 | 455.03 | 444.97 |
| Scloud+ 384 AES | scalar | 25314.43 | 25660.23 | 25792.63 |
| Scloud+ 384 AES | neon | 1166.20 | 973.23 | 981.30 |
| Scloud+ 512 AES | scalar | 52185.47 | 52394.23 | 52355.07 |
| Scloud+ 512 AES | neon | 2336.10 | 1880.83 | 1868.20 |
| Frost 128 AES API_PKC | scalar | 3251.07 | 3199.67 | 3283.57 |
| Frost 192 AES API_PKC | scalar | 9280.87 | 9013.90 | 9159.63 |
| Frost 256 AES API_PKC | scalar | 19660.63 | 19025.40 | 19171.73 |
| Frost 384 AES API_PKC | scalar | 43517.10 | 46535.73 | 46939.20 |
| Frost 512 AES API_PKC | scalar | 79143.83 | 92416.07 | 92956.30 |

Scloud+ 128 的 NEON 路径相对本库标量路径约快 **26.3× / 26.3× / 31.2×**，分别对应三项操作。这个差异同时包含上游向量矩阵与硬件 AES 相对软件 AES 的收益，属于固定上游实现的同机对照。Frost 表中是 API_PKC 标量参考路径，原语和参数构造与 Scloud+ 不同。

KeyGen 计时包括密钥对象分配和随机源调用；Encaps/Decaps 在预创建操作上下文和输出缓冲区上计时，包含完整算法流程及其内部临时分配。每次使用新密钥，共享秘密比对与对象释放在计时之外。当前未采集硬件周期、阶段热点或工作区峰值。x86 QEMU TCG 本轮用于正确性验证，未发布硬件性能数字。

本次采样的源码指纹为 `e054a180a93cd518846efc5292810e45566fe834d75d5313a18d69a57d8f53a3`。采样发生在首版实现提交前，JSON 中的 `base_git_commit` 指向此前设计提交，具体参与本轮构建与测试的自有源码由文件哈希明确标识。

**下一阶段**

优先将 Frost 的 AES 状态改为可重入的原语接口，补齐专用 NEON/AVX2 矩阵内核与阶段采样，分别测量原语替换和矩阵优化的收益；随后接入 OpenSSL Provider、RVV 与自描述密钥文件格式。上游侧信道问题与完整内存分配失败处理另列工程工作，当前不作为已完成的安全加固。
