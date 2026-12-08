# OpenSSL Provider

[English](../en/provider.md) · [文档目录](../README.md)

[`integrations/openssl/provider.c`](../../integrations/openssl/provider.c) 通过 `OSSL_provider_init()` 提供 OpenSSL 3 KEYMGMT/KEM。算法列表由实际原生 KEM 构建选择生成，目前覆盖 Scloud+ 与 MAMBA-Frost。Provider 复用 `libpqforge`，每个完整算法身份注册一次，后端通过参数选择。

## 构建与加载

`PQFORGE_PROVIDER` 默认开启。构建模块位于 `<build>/ossl-modules`，安装模块位于 `<prefix>/lib/ossl-modules`；macOS 扩展名为 `.dylib`，Linux 为 `.so`。安装步骤见 [构建](build.md)。

```sh
openssl list -provider-path /tmp/pqforge-install/lib/ossl-modules \
  -provider default -provider pqforge -kem-algorithms
/tmp/pqforge-install/bin/pqforge test --api evp \
  --provider-path /tmp/pqforge-install/lib/ossl-modules
```

也可通过 `OPENSSL_MODULES` 指定模块目录。应用显式加载提供随机服务的 Provider 和 pqforge，并使用独立 `OSSL_LIB_CTX` 与属性 `provider=pqforge`。Provider 子上下文使用宿主 `RAND_bytes_ex()`；随机服务不可用时生成或封装失败。

## 密钥与 KEM 操作

KEYMGMT 支持生成、raw 导入导出、尺寸与身份查询、存在性检查、匹配和复制。公钥 `pub` 和私钥 `priv` 都是 octet string。同时导入两者时检查一致性；公开选择的导出只返回公钥。

私钥复制通过引用计数共享只读核心对象，公开选择的复制创建仅含公钥的对象。原生 raw 密钥可经 `EVP_PKEY_fromdata()` 导入，EVP raw 密钥也可由核心 API 使用。

私钥导入执行格式、系数和内嵌公钥哈希检查；`EVP_PKEY_private_check()` 的完整代数关系校验尚未实现，会返回失败。`bits` 和 `security-bits` 是参数目标标签，`max-size` 为密文长度。

| 参数 | 类型 | 用途 |
|---|---|---|
| `pqforge-backend` | UTF-8 | 生成、初始化或操作上下文选择后端 |
| `pqforge-actual-backend` | UTF-8 | 查询实际后端 |
| `pqforge-algorithm` | UTF-8 | 查询完整算法身份 |
| `pqforge-source-commit` | UTF-8 | 查询上游源码版本 |
| `pqforge-ciphertext-bytes` | size_t | 查询密文长度 |
| `pqforge-shared-secret-bytes` | size_t | 查询共享秘密长度 |

后端名包括 `auto`、`scalar`、`neon`、`avx2`、`rvv`，实际支持以构建与运行时能力为准。不可用后端、未知值或类型错误会失败。设置新后端成功后才替换旧操作，失败时旧操作仍可用。尚未绑定密钥时，实际后端为 `unresolved`。

`EVP_PKEY_encapsulate()` 和 `EVP_PKEY_decapsulate()` 支持空输出查询长度，实际调用检查容量和密文尺寸。正确长度的无效密文返回成功与替代秘密；容量失败保留输出，内部失败按核心约定擦除。错误通过 OpenSSL error queue 传递，详见 [API](api.md)。

## 并发、生命周期与安装应用

每线程使用独立 `EVP_PKEY_CTX`，可共享只读 `EVP_PKEY`。操作和复制上下文保留密钥及 Provider 引用，用户释放父句柄后已有操作仍可运行。后续算法查找和线程随机服务需要相应 Provider 保持可用。Frost 原生参考 AES 仍按参数实例串行保护。

[`examples/evp.c`](../../examples/evp.c) 只链接 OpenSSL，由 Provider 在运行时加载核心库。安装模块通过相对 RPATH 查找同一安装包中的核心库。

```sh
/tmp/pqforge-consumer/evp_example /tmp/pqforge-install/lib/ossl-modules \
  scloudplus-ngcc2026-128-aes auto
python3 tools/benchmark.py --binary /tmp/pqforge-build/pqforge \
  --api evp --provider-path /tmp/pqforge-build/ossl-modules \
  --environment native --samples 30 --output /tmp/pqforge-evp.json
```

native 与 EVP 结果分别使用 `native-api` 和 `evp-api`。密钥生成包含密钥分配与随机调用，封装与解封装在预创建的操作上计时；检查和释放位于计时之外。完整采样口径见 [性能采集](performance-collection.md)。

## 验证范围与现有限制

已有验证覆盖 native/EVP 双向密钥导入与封装/解封装、raw 尺寸和字节、公开导出范围、长度查询、短缓冲区、无效密文替代秘密、后端错误、复制及释放顺序、四线程共享密钥，以及宿主随机服务缺失时的失败行为。

已有构建检查包含 Release、部分参数的 ASan/UBSan、关闭 SIMD 或 Frost 的裁剪配置，以及安装后的外部 EVP 应用、CLI 和 pkg-config。历史执行记录见 [源码目录验证](../../tests/results/source-layout-validation.json)。当前构建由 CTest 生成对应测试；修改后执行这些测试，并记录本次构建对象与结果。

完整私钥代数关系检查、全面分配失败注入、PEM/DER、PKCS#8、自描述密钥容器、签名 Provider 和 TLS 组协商尚未提供。
