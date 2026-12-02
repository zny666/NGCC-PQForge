PQForge 0.2 框架完善与验证
==========================

日期：2026-12-02。当前版本为 `0.2.0-dev`。本轮将 OpenSSL Provider 从接口设计落地为可加载模块，并补齐 native/EVP 双向互操作、操作级后端选择、安装后的独立应用示例、pkg-config 与可裁剪参数构建。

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

**同机native/EVP基准**

CPU：Apple M4 Pro；Apple LLVM21.0.0，Release `-O3 -DNDEBUG`；OpenSSL3.6.5。Scloud+ NEON仍采用固定上游矩阵/AES内核，标量算法禁用编译器向量化。单线程、未绑核，每实例30次采样，先执行暖机与正常/隐式拒绝检查；在构建和测试结束后独立采样。

两入口都在计时外建立算法/生成上下文及操作上下文；KeyGen计时包括本入口的密钥分配和随机调用，Encaps/Decaps包含完整算法操作及其内部临时分配。每次使用新密钥，秘密比对和对象释放位于计时之外。

下表为平均时间，单位µs：

| 算法与后端 | 入口 | KeyGen | Encaps | Decaps |
|---|---|---:|---:|---:|
| Scloud+128 scalar | native | 2623.43 | 2654.23 | 2647.73 |
| Scloud+128 scalar | EVP | 2663.00 | 2650.57 | 2662.97 |
| Scloud+128 NEON | native | 103.93 | 101.03 | 87.07 |
| Scloud+128 NEON | EVP | 108.03 | 100.80 | 87.83 |
| Frost128 API_PKC scalar | native | 3193.23 | 3155.20 | 3244.70 |
| Frost128 API_PKC scalar | EVP | 3258.37 | 3233.10 | 3303.07 |

这两批样本来自先后独立的采样时段，受未绑核、系统负载及调频影响；其中部分EVP均值低于native。当前已测得两入口完整耗时，Provider固定开销尚未通过交错配对或阶段计时辨识。表中差值按两批实测保留，不解释成固定接入成本或优化收益。

全部15个实例、两种入口，共2700次计时操作的原始纳秒样本与统计保存在：

- [native JSON](../benchmarks/results/20261202-arm64-native.json) / [native CSV](../benchmarks/results/20261202-arm64-native.csv)
- [EVP JSON](../benchmarks/results/20261202-arm64-evp.json) / [EVP CSV](../benchmarks/results/20261202-arm64-evp.csv)

两批记录的源码指纹一致：`7777df0459d651f48fcd736a41e2376ae3199a20306d97c0e8b12dd4c7116f92`。JSON记录本轮自有源码文件SHA-256、构建目录二进制哈希、上游commit、实际后端、CPU/编译与采样信息。采样在本轮实现提交前完成，`base_git_commit`指向此前首版提交，具体源码由文件哈希标识。

**保留的后续工作**

Frost参考软件AES仍按参数实例串行保护；专用SIMD、RVV、阶段热点与周期测量、语言绑定、PEM/DER/PKCS#8与自描述密钥文件容器尚待实现。私钥导入完成格式、系数与哈希检查，完整私钥代数关系校验尚未实现，EVP完整私钥检查明确返回失败。上游侧信道加固与完整分配失败注入仍属后续工程范围。
