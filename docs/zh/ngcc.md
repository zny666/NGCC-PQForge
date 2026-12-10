# NGCC 模块、验证与 KAT

[English](../en/ngcc.md) · [文档目录](../README.md)

PQForge 接入 119 个候选的参考源码，涵盖 KEM、签名、密钥交换和哈希。候选编号与名称见 [索引](../../vendor/CANDIDATES.md)，来源见 `metadata/ngcc/candidates.json` 与 `vendor/ngcc/upstream.json`。修复源码、构建规则和冻结的 KAT 摘要随仓库提供，模块由本机编译。

原生 KEM 适配接口与通用 NGCC 模块接口分别使用 `crypto.h` 和 `ngcc.h`。Provider 经原生路径注册 Scloud+ 和 MAMBA-Frost；reference 和 asm 模块通过通用 NGCC 接口调用。

## 构建与调用

候选参考模块和 asm 模块在隔离工作目录中构建。完整的选择与安装规则见 [构建](build.md)，架构优化接入见 [优化](optimization.md)。

```sh
# 所有候选的参考模块
cmake -S . -B /tmp/pqforge-ngcc -DCMAKE_BUILD_TYPE=Release \
  -DPQFORGE_CANDIDATES=all \
  -DPQFORGE_KEM_20_BACKENDS=reference \
  -DPQFORGE_KEM_35_BACKENDS=reference \
  -DPQFORGE_PROVIDER=OFF
cmake --build /tmp/pqforge-ngcc --parallel 1

/tmp/pqforge-ngcc/pqforge ngcc list /tmp/pqforge-ngcc/modules
/tmp/pqforge-ngcc/pqforge ngcc info \
  /tmp/pqforge-ngcc/modules/kem-01/lib/libAigis-enc1.so
/tmp/pqforge-ngcc/pqforge ngcc test \
  /tmp/pqforge-ngcc/modules/kem-01/lib/libAigis-enc1.so
```

`pqforge-ngcc` 提供相同入口。独立批量构建工具 `tools/build_ngcc.py` 支持 `--only`、JSON `--selection`、隔离 `--work-dir` 和 `--module-output`；具体选择规则见 [构建](build.md)。修改编译选项或兼容头后应重新构建，避免复用旧对象。

## 模块接口与所有权

公共头为 [`pqforge/ngcc.h`](../../include/pqforge/ngcc.h)。`pqf_ngcc_open()` 加载可信的本地模块，`pqf_ngcc_info()` 返回候选 ID、参数、类型和缓冲区尺寸。

| 类型 | 操作 |
|---|---|
| KEM | keygen、encaps、decaps |
| 签名 | keygen、sign、verify |
| 哈希 | 按 bit 指定消息长度的 hash |
| 密钥交换 | 双方初始化、逐轮消息、双方派生共享秘密 |

`PQF_BUFFER.capacity` 表示容量，`length` 表示输入或实际输出长度。KEX 元数据给出双方最大长度，某一方的密钥或状态可能较短或为空，调用时须保留其实际长度。消息和状态由调用者持有。哈希缓冲区至少包含消息 bit 长度向上取整后的字节数。

每个句柄持有独立 DRNG 状态，由随机回调或系统随机源播种；`pqf_ngcc_seed()` 用于确定性测试。参考调用在全局锁内恢复并保存该句柄状态，保护上游可变全局数据。关闭句柄会清理随机状态；输出秘密由调用者用 `pqf_cleanse()` 清除。

## 验证与 KAT

正常流程与 KAT 分开执行、分别记录。正常流程检查 KEM 双方秘密一致、签名往返及修改消息拒绝、KEX 双方结果一致、哈希重复输入一致和输入改变后的摘要变化。KAT 重放固定输入，并与冻结预期逐字节或逐摘要比较。

发布向量可复现时保留原预期。向量缺失、参数混用、实现版本不符，或修复改变输出时，可以建立本地 KAT：保留原文件及摘要，明确生成依据、固定种子、消息、参数、字段、程序和记录数。

先冻结预期，再由被测模块重放。采用独立驱动、独立原语或独立计算路径交叉检查；若共用算法核心，记录共用范围。本地 KAT 证明修复实现能重现冻结结果，算法安全性与规范覆盖范围分别说明。

完整修复验收须覆盖所选参数的正常流程、异常输入和适用 KAT，收据绑定模块、测试程序、预期清单与源码摘要。

```sh
python3 tools/test_ngcc.py --source vendor/ngcc \
  --build-report /path/to/build.json \
  --runner /path/to/pqforge-ngcc \
  --output /path/to/native-results --mode native
python3 tools/test_ngcc.py --source vendor/ngcc \
  --build-report /path/to/build.json \
  --runner /path/to/pqforge-ngcc \
  --output /path/to/kat-results --mode kat
```

逐参数执行状态与覆盖范围见 [verification.json](../../tests/results/ngcc/verification.json) 和 [verification.tsv](../../tests/results/ngcc/verification.tsv)。源码交付与目录迁移记录见 [交付收据](../../tests/results/source-delivery.json) 和 [目录验证](../../tests/results/source-layout-validation.json)。记录绑定测试时的模块与源码摘要；后续修复按本节流程验证并生成新收据。

官方 Phoenix 四个宽输出参数保持明确受限行为，独立实验实例使用不同名称，见 [Phoenix 说明](../../vendor/ngcc/sign-19/README.md)。Garnet 修正版 KAT 的覆盖限制见 [Garnet 说明](../../vendor/ngcc/hash-11/README.md)。UVW 的长时验收状态按逐参数记录保留。

## 模块分发

```sh
python3 tools/package_ngcc.py \
  --build-reports /path/to/build.json \
  --output /path/to/ngcc-modules
```

分发包保存候选目录结构和包含二进制 SHA-256 的 `modules.json`，按架构分包。同一候选多次重建时，按旧到新传入构建记录，采用最后一份。模块仍依赖相应平台的系统库、OpenSSL/GMP。源码来源及许可证见 [vendor](../../vendor/README.md)，性能统计见 [性能采集](performance-collection.md)。


## 模块内存与实际输出长度

模块元数据提供声明容量，成功 API 返回实际长度。[内存与尺寸合并表](../../benchmarks/ngcc-opt-aarch64/memory/comparison.csv)
分别记录公钥、私钥、密文、签名、共享秘密和摘要的适用字段；KEX 另保留双方密钥与每轮消息长度。
字段口径与三案例验证流程见 [内存采集](memory-collection.md)。
