# 原生 C API 契约

[English](../en/api.md) · [文档目录](../README.md)

公共头文件为 [`pqforge/crypto.h`](../../include/pqforge/crypto.h)，函数由 `libpqforge` 提供。本接口用于已接入的原生 KEM；通用候选模块的四类操作见 [NGCC](ngcc.md)。成功返回 `PQF_OK`，错误返回负数，可用 `pqf_error_string()` 查询。

## 对象与后端

创建 `PQF_LIBCTX` 后，使用 `pqf_kem_fetch()` 选择完整算法身份和后端。`auto` 优先选择本机可执行的向量实现，再选择标量；显式请求不可用后端会报错。`pqf_impl_count()` 与 `pqf_impl_info()` 列举当前构建的实例。安全位数是参数的目标标签。

上下文、算法和密钥使用引用计数，操作上下文保留算法和密钥。创建操作后可释放父句柄，操作仍有效。密钥只读，每线程使用独立操作上下文。`pqf_key_up_ref()` 保留密钥，`pqf_key_info()` 查询身份，`pqf_key_has_private()` 查询是否含私钥。同一算法身份的不同后端可使用同一密钥；不同身份的密钥被拒绝。

自定义随机回调和 `random_user` 由调用者管理，须存活到相关对象使用结束，并自行处理并发。Frost 的原生参考 AES 路径按参数实例串行保护上游状态；回调应避免递归调用同一 Frost 实例。

## 密钥、容量与所有权

`pqf_key_generate()` 创建包含公钥的私钥对象。公钥导入检查长度；私钥导入检查长度、秘密系数编码范围和内嵌公钥哈希，完整公私钥代数关系未重新计算。raw 字节格式沿用上游，调用者须保存完整算法身份。

`pqf_key_export_public/private(key, NULL, 0, &written)` 查询长度。实际导出要求足够容量，私钥只能通过显式私钥导出函数取得。公共层拒绝错误尺寸、容量不足和输入输出重叠。

释放私钥会擦除库内秘密。导出的秘密由调用者用 `pqf_cleanse()` 清除。封装可使用公钥或私钥对象，解封装要求私钥。

## 失败语义

正确长度的无效密文执行隐式拒绝，返回 `PQF_OK` 与确定性的替代秘密。随机源失败返回 `PQF_ERR_RANDOM`；封装内部失败擦除密文和共享秘密，解封装内部失败擦除共享秘密。参数或容量检查失败时保留调用者缓冲区。Frost 的显式原语失败返回 `PQF_ERR_INTERNAL`。

当前保留上游的部分内存分配路径，完整分配失败注入尚未完成。

## 示例

[`examples/kem.c`](../../examples/kem.c) 演示上下文创建、算法选择、尺寸查询、密钥生成、封装、解封装和释放，可通过安装后的 `find_package(PQForge CONFIG)` 构建。应用应按其协议要求结合认证与 KDF 使用共享秘密。安装见 [构建](build.md)，EVP 接入见 [Provider](provider.md)。
