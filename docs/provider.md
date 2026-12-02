PQForge OpenSSL Provider
=======================

Provider 实现位于 `integrations/openssl/provider.c`，通过 `OSSL_provider_init()` 导出 OpenSSL 3 模块。KEYMGMT 与 KEM 算法列表由 CMake 根据核心的构建参数生成；每个完整算法身份登记一次，各架构后端通过参数选择。Provider 的密码操作复用 `libpqforge`。

**构建与加载**

`PQFORGE_PROVIDER` 默认开启。构建目录为 `<build>/ossl-modules`，安装目录为 `<prefix>/lib/ossl-modules`。macOS 模块扩展名为 `.dylib`，Linux 为 `.so`。

```sh
openssl list -provider-path /tmp/pqforge-install/lib/ossl-modules \
  -provider default -provider pqforge -kem-algorithms
/tmp/pqforge-install/bin/pqforge test --api evp \
  --provider-path /tmp/pqforge-install/lib/ossl-modules
```

也可以通过 `OPENSSL_MODULES` 指定模块目录。应用应显式加载 default 或其他提供随机服务的 Provider，并加载 pqforge。应用使用独立 `OSSL_LIB_CTX`，以属性查询 `provider=pqforge` 请求完整算法身份。Provider 子上下文镜像宿主的 Provider 集合，随机回调使用 `RAND_bytes_ex()`；宿主随机服务不可用时生成/封装失败。

**KEYMGMT 与密钥**

支持生成、raw 导入导出、尺寸/算法查询、存在性检查、匹配和复制。公钥参数为 OpenSSL 的 `pub`，私钥参数为 `priv`，两者均为 octet string。私钥导入检查核心的格式、系数范围和内嵌公钥哈希；同时提供 `pub` 和 `priv` 时，另检查两者一致。公开选择的导出只返回公钥。

私钥对象复制通过引用计数共享只读核心密钥，公开选择的复制生成只含公钥的对象。操作上下文保留密钥引用，可在调用者释放 EVP_PKEY 后继续使用。原生 raw 密钥可通过 `EVP_PKEY_fromdata()` 导入，EVP raw 密钥可通过核心导入 API 使用。

`bits` 与 `security-bits` 当前返回参数集的目标安全标签；`max-size` 返回密文长度。它们是当前实验方案的元数据。公共与快速格式检查可用；完整私钥代数关系验证尚未实现，`EVP_PKEY_private_check()` / 完整私钥校验返回失败，避免把格式检查报告成完整关系校验。

**KEM 参数**

| 参数 | 类型 | 使用阶段 |
|---|---|---|
| `pqforge-backend` | UTF-8 字符串 | 密钥生成、封装/解封装初始化或操作上下文设置 |
| `pqforge-actual-backend` | UTF-8 字符串 | 查询实际操作后端；新生成密钥也可查询生成后端 |
| `pqforge-algorithm` | UTF-8 字符串 | 查询完整算法身份 |
| `pqforge-source-commit` | UTF-8 字符串 | 操作上下文查询上游源码版本 |
| `pqforge-ciphertext-bytes` | size_t | 查询密文长度 |
| `pqforge-shared-secret-bytes` | size_t | 查询秘密长度 |

后端值为 `auto`、`scalar`、`neon`、`avx2`、`rvv`。显式不可用后端、未知值或错误参数类型会失败。重新设置操作后端会先创建新核心操作，成功后才替换旧操作；失败时原操作仍可使用。核心的相同身份密钥保持跨后端兼容。

`EVP_PKEY_encapsulate()` / `EVP_PKEY_decapsulate()` 支持空输出的长度查询，实际调用检查容量与密文长度。正确长度的无效密文执行核心隐式拒绝并返回成功与替代秘密。错误通过 OpenSSL error queue 传递；容量检查失败保留输出缓冲区，核心内部失败按核心约定擦除输出。

`pqforge-actual-backend` 在尚未绑定密钥的操作中返回 `unresolved`。Provider 不提供 RSA 的可选 KEM operation 模式，显式请求该参数会失败。

**并发与生命周期**

每线程使用独立 EVP_PKEY_CTX，共享只读 EVP_PKEY。复制 KEM 上下文时重新建立核心操作并保留密钥。已有操作持有 Provider 引用，释放用户的 Provider 句柄和密钥句柄后仍能使用这些操作；卸载 Provider 会影响后续算法查找，因此新建操作与线程随机服务需要相应 Provider 继续可用。Frost 参考 AES 仍按参数实例串行保护。

**示例与评测**

`examples/evp.c` 只链接 OpenSSL，运行时加载 Provider：

```sh
/tmp/pqforge-consumer/evp_example /tmp/pqforge-install/lib/ossl-modules \
  scloudplus-ngcc2026-128-aes auto
python3 tools/benchmark.py --binary /tmp/pqforge-build/pqforge \
  --api evp --provider-path /tmp/pqforge-build/ossl-modules \
  --environment native --samples 30 --output /tmp/pqforge-evp.json
```

EVP 与 native 基准都在计时前创建算法/生成上下文，封装/解封装在预创建操作上计时。密钥生成包括相应 API 的密钥分配与随机调用，样本使用新密钥；检查、上下文创建与释放在计时之外。结果以 `evp-api` 或 `native-api` 分开记录。当前尚未提供 PEM/DER 编解码、PKCS#8、自描述密钥文件容器或 TLS 组协商。
