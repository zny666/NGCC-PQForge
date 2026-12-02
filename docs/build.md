PQForge 构建与验证
=================

NGCC 全候选参考接入与四类 C 接口、批量构建及测试步骤见 [NGCC 接入说明](ngcc.md)。

本实现里程碑接入 Scloud+ NGCC-2026 的五组 AES 参数。标量实现与本机对应的 NEON 或 AVX2 后端同时存在，由公共 API 显式选择或自动调度。它们目前调用固定上游的矩阵与编码实现，性能不能归为 PQForge 自研内核的独立收益。

另接入 MAMBA-Frost 五参数的标量参考路径，身份为 `mamba-frost-ngcc2026-{level}-aes-apipkc`。提交包的 SHAKE 名称接口实际使用 API_PKC 的 SM3 pseudoXOF；本库使用 OpenSSL SM3 重现该扩展函数，并用固定摘要核对兼容性。OpenSSL Provider 已实现 KEYMGMT/KEM，可通过 EVP 生成/导入/导出密钥、封装和解封装。原生 SHAKE 变体、Frost SIMD、RVV、文件密钥容器及语言绑定属于后续实现范围。

Frost 所有参数启用上游的逐行矩阵路径，避免封装/解封装在调用线程栈上放置完整矩阵；密钥生成仍在堆上分配完整矩阵。参考软件 AES 的全局状态由适配层按参数实例加锁保护，该路径的并发调用保证结果正确，吞吐仍串行。自定义随机回调应独立生成随机字节，避免递归执行同一 Frost 参数实例。

**依赖与构建**

需要 C11 编译器、CMake >= 3.20、OpenSSL >= 3.0，以及已固定版本的上游源码。上游不随本仓库分发：

```sh
git clone https://github.com/scloudplus/scloudplus.git /tmp/pqforge-scloud-upstream
git -C /tmp/pqforge-scloud-upstream checkout 088920a10bb5bb8e8270c6fc26ca2ea28cb5d609
git clone --filter=blob:none --sparse https://github.com/ngcc-dev/ngcc-harness.git /tmp/pqforge-ngcc
git -C /tmp/pqforge-ngcc checkout dc66c6cb3c06e75bdea0048e21fa4e13c63f00af
git -C /tmp/pqforge-ngcc sparse-checkout set kem-20 api
cmake -S . -B /tmp/pqforge-build -DCMAKE_BUILD_TYPE=Release \
  -DPQFORGE_SCLOUD_SOURCE=/tmp/pqforge-scloud-upstream \
  -DPQFORGE_FROST_SOURCE=/tmp/pqforge-ngcc
cmake --build /tmp/pqforge-build --parallel 4
ctest --test-dir /tmp/pqforge-build --output-on-failure
```

macOS/Homebrew 可额外传入 `-DOPENSSL_ROOT_DIR=/opt/homebrew/opt/openssl@3`。为避免多参数的上游全局符号冲突，本里程碑以隐藏符号的私有动态库隔离算法实例，并在核心注册表中静态登记；安装时需要一并安装这些私有动态库。静态单库打包留待后续符号命名空间改造。

`PQFORGE_LEVELS` 控制参数集，例如 `-DPQFORGE_LEVELS=128` 用于慢速模拟环境。测试与默认 CLI 算法从注册表选择，支持不含128级的配置；空参数集被拒绝，重复参数去重。`-DPQFORGE_SIMD=OFF` 只构建标量后端，`-DPQFORGE_PROVIDER=OFF` 关闭 Provider 模块构建。

**使用与基准**

```sh
/tmp/pqforge-build/pqforge list
/tmp/pqforge-build/pqforge info --algorithm scloudplus-ngcc2026-128-aes --backend auto
/tmp/pqforge-build/pqforge test --algorithm scloudplus-ngcc2026-128-aes --backend auto
/tmp/pqforge-build/pqforge speed --algorithm scloudplus-ngcc2026-128-aes --backend scalar --samples 20
/tmp/pqforge-build/pqforge speed --algorithm scloudplus-ngcc2026-128-aes --backend neon --samples 20
/tmp/pqforge-build/pqforge test --algorithm mamba-frost-ngcc2026-128-aes-apipkc --backend scalar
/tmp/pqforge-build/pqforge test --api evp --provider-path /tmp/pqforge-build/ossl-modules
/tmp/pqforge-build/pqforge speed --api evp --provider-path /tmp/pqforge-build/ossl-modules --samples 30
```

x86 使用 `--backend avx2`。显式请求不可用后端返回错误，不自动替换。AES向量实现还需要CPU的AES指令，x86还检查OSXSAVE、XCR0、BMI2及POPCNT；RVV返回不可用。

`speed` 输出 JSON原始纳秒样本。密钥生成计时包含新密钥分配和随机源调用；封装/解封装在预创建的操作上下文上计时，包含算法完整流程，输入输出缓冲区预分配。释放对象、对照检查和JSON写出在计时之外。一次完整暖机和正确性/隐式拒绝检查在采样之前完成，计时操作仍逐次验证共享秘密。

`--api native` 是默认入口；`--api evp` 在独立 OpenSSL LIB_CTX 中加载 default 与 pqforge。两入口使用同一 JSON schema，`scope` 分别为 `native-api`、`evp-api`。CLI 拒绝未知/重复选项、缺少值和不适用的参数。默认算法是本次构建注册的第一个参数集。

每次生成新密钥，不使用持久展开缓存；当前没有硬件周期计数、阶段采样和完整工作区峰值统计。JSON 包含 CPU、OS、编译器、基础 C flags、OpenSSL 版本和环境标签；通过 `--environment native` 或 `--environment qemu-tcg` 显式标注。标量算法禁用编译器向量化，Scloud+ NEON 另加 `-march=armv8-a+crypto`，AVX2 另加 `-mavx2 -mbmi2 -mpopcnt -maes`。当前未绑核。QEMU TCG 的结果用于功能可行性。

**验证范围**

CTest重放 Scloud+ 固定上游提供的每参数集10组KAT，逐字节比较公钥、私钥、密文和共享秘密，并分别运行本机可执行后端。Frost 重建每参数集10组KAT，按上游规定去掉空行后，对照固定清单中的 SHA-256。另检查后端对照、跨算法密钥拒绝、对象生命周期、私钥格式、缓冲区容量、随机源失败及失败输出擦除、隐式拒绝和四线程隔离。

Provider 测试覆盖全部可执行实例的 EVP/native 双向操作、raw 导入导出、EVP 密钥生成、长度查询与容量检查、重复对象生命周期、共享密钥的独立四线程上下文、错误参数及宿主随机服务不可用。完整私钥代数关系校验尚未实现，EVP 的完整私钥检查明确返回失败。

```sh
cmake -S . -B /tmp/pqforge-asan -DCMAKE_BUILD_TYPE=Debug \
  -DPQFORGE_SCLOUD_SOURCE=/tmp/pqforge-scloud-upstream \
  -DPQFORGE_FROST_SOURCE=/tmp/pqforge-ngcc \
  -DPQFORGE_LEVELS=128 -DPQFORGE_SANITIZE=ON
cmake --build /tmp/pqforge-asan --parallel 4
ctest --test-dir /tmp/pqforge-asan --output-on-failure
```

验证结果证明的是固定实现的兼容性与执行行为。上游采样/译码仍有公开的侧信道问题，本次集成没有声称消除这些问题；来源与实现状态见 `metadata/scloudplus.json`。

**安装与外部程序集成**

```sh
cmake --install /tmp/pqforge-build --prefix /tmp/pqforge-install
cmake -S examples -B /tmp/pqforge-consumer -DCMAKE_PREFIX_PATH=/tmp/pqforge-install
cmake --build /tmp/pqforge-consumer
/tmp/pqforge-consumer/kem_example
/tmp/pqforge-consumer/kem_example mamba-frost-ngcc2026-128-aes-apipkc scalar
/tmp/pqforge-consumer/evp_example /tmp/pqforge-install/lib/ossl-modules
/tmp/pqforge-install/bin/pqforge test --api evp --provider-path /tmp/pqforge-install/lib/ossl-modules
```

外部程序通过 `find_package(PQForge CONFIG)` 与 `PQForge::Crypto` 链接。安装包仍需宿主 OpenSSL 共享库，算法私有动态库由安装规则一起部署。`PQFORGE_FROST_SOURCE` 可省略，此时只构建 Scloud+。GitHub Actions 提供 Linux x86/ARM Release、sanitizer 与安装集成流程。

Provider 安装在 `lib/ossl-modules`，macOS 文件为 `pqforge.dylib`，Linux 为 `pqforge.so`；通过相对 RPATH 找到核心库。原生 C 程序也可使用 `PKG_CONFIG_PATH=/tmp/pqforge-install/lib/pkgconfig pkg-config --cflags --libs pqforge`。EVP 示例只链接 OpenSSL，由 Provider 在运行时引入核心库，详见 `docs/provider.md`。
