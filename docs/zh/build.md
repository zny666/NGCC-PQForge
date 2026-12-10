# 构建、裁剪与安装

[English](../en/build.md) · [文档目录](../README.md) · [贡献与维护](update-rule.md)

PQForge 随仓库提供候选源码。默认 CMake 构建 Scloud+ 和 MAMBA-Frost 的原生适配后端；其他候选及架构优化模块通过候选、参数和后端选择接入。模块调用方式见 [NGCC](ngcc.md)，原生 API 见 [API 契约](api.md)。

## 依赖与快速开始

需要 C/C++ 编译器、Python ≥ 3.9、CMake ≥ 3.20、make、OpenSSL ≥ 3.0 和 GMP。macOS ARM64 的 CTL 路径另需 MPFR；Linux 的 CTL 路径使用 GCC 的 libquadmath。

Ubuntu 可安装 `build-essential cmake libssl-dev libgmp-dev libmpfr-dev python3`；macOS 可通过 Homebrew 安装 `cmake openssl@3 gmp mpfr`。

```sh
git clone https://github.com/zny666/NGCC-PQForge.git PQForge
cd PQForge
cmake -S . -B /tmp/pqforge-build -DCMAKE_BUILD_TYPE=Release
cmake --build /tmp/pqforge-build --parallel 4
ctest --test-dir /tmp/pqforge-build --output-on-failure
/tmp/pqforge-build/pqforge list
```

macOS 可追加 `-DOPENSSL_ROOT_DIR=/opt/homebrew/opt/openssl@3`。`PQFORGE_NGCC_SOURCE` 指定完整基线快照，`PQFORGE_OPT_SOURCE` 指定与构建目标匹配的优化快照；来源摘要在构建时校验。AArch64、x86_64 和 RVA23 的优化源码分别存放在对应 `vendor/ngcc-opt-*` 目录，实际可选参数以各候选清单为准。

## 选择候选、参数与后端

候选 ID 见 [候选索引](../../vendor/CANDIDATES.md)。变量名将 ID 中的连字符替换为下划线并转大写，例如 `kem-01` 对应 `PQFORGE_KEM_01_PARAMETERS`。

| 配置 | 含义 |
|---|---|
| `PQFORGE_CANDIDATES` | 候选 ID 列表；`all` 选全部候选，空值选核心库 |
| `PQFORGE_<ID>_PARAMETERS` | 独立参数列表；`all` 选择所选后端支持的全部参数 |
| `PQFORGE_<ID>_BACKENDS` | 后端列表；未指定时使用默认选择 |
| `PQFORGE_SELECTION` | JSON 选择文件，替代候选与逐候选选择 |
| `PQFORGE_LEVELS` | 原生适配后端的默认参数集 |
| `PQFORGE_SIMD` | 是否默认构建本机 SIMD 适配后端 |
| `PQFORGE_NGCC` | 通用模块加载器；选择 reference 或 asm 时须开启 |
| `PQFORGE_PROVIDER` | 是否构建 Provider；只有选中已接入 Provider 的原生 KEM 才生成 |
| `BUILD_TESTING` | 是否生成测试与 CTest 用例 |

`scalar` 用于已接入的原生 KEM，`avx2` 用于 x86_64 的 Scloud+ 原生优化适配，`reference` 用于候选参考模块。AArch64 和 RVA23 优化通过 `asm` 选择已有清单覆盖的参数，接入说明见[优化](optimization.md)。不可用的后端或未知参数会报错。Scloud+ 与 Frost 的原生参数可用 `128` 等简写；其他参数使用提交的完整名称。列表用分号，Shell 中应加引号。

```sh
# 在 x86_64 主机仅选择 Scloud+-128 的 AVX2 后端
cmake -S . -B /tmp/pqforge-avx2 \
  -DPQFORGE_CANDIDATES=kem-35 \
  -DPQFORGE_KEM_35_PARAMETERS=128 \
  -DPQFORGE_KEM_35_BACKENDS=avx2

# 指定参考参数
cmake -S . -B /tmp/pqforge-reference \
  '-DPQFORGE_CANDIDATES=kem-01;hash-11' \
  -DPQFORGE_KEM_01_PARAMETERS=Aigis-enc1 \
  -DPQFORGE_HASH_11_PARAMETERS=Garnet_768

# 查询候选实际参数名
python3 tools/build_selection.py --source vendor/ngcc \
  --work /tmp/pqforge-parameter-list --list-candidate kem-01
```

JSON 可同时选择参考与 asm 后端，但每个所选参数都须由所选后端支持。完整示例见 [build-selection.json](../../examples/build-selection.json)。

```json
{
  "schema": 1,
  "candidates": [
    {"id": "kem-20", "parameters": ["192", "256"], "backends": ["scalar"]},
    {"id": "kem-01", "parameters": ["Aigis-enc1"], "backends": ["reference"]}
  ]
}
```

```sh
cmake -S . -B /tmp/pqforge-selected \
  -DPQFORGE_SELECTION="$PWD/examples/build-selection.json"
cmake --build /tmp/pqforge-selected --parallel 4
```

未指定选择时使用 Scloud+、Frost 的默认适配后端。`PQFORGE_SIMD=OFF` 关闭默认 SIMD，`PQFORGE_FROST=OFF` 从默认候选中移除 Frost；显式选择优先。`candidates: []` 或空的 `PQFORGE_CANDIDATES` 可只构建核心库。reference 和 asm 通过通用模块接口调用；EVP 使用已接入 Provider 的原生 KEM。

## 构建结果与安装

精确选择写入 `generated/selection.json`，安装到 `share/pqforge/selection.json`。参考模块位于 `modules/<id>/lib/`，asm 模块位于 `asm-modules/<id>/lib/`；安装时保留各自模块目录。参考和 asm 在隔离工作目录中原生构建，跨架构配置会报错。

```sh
cmake --install /tmp/pqforge-selected --prefix /tmp/pqforge-install
cmake -S examples -B /tmp/pqforge-consumer \
  -DCMAKE_PREFIX_PATH=/tmp/pqforge-install
cmake --build /tmp/pqforge-consumer
/tmp/pqforge-consumer/kem_example
/tmp/pqforge-consumer/evp_example /tmp/pqforge-install/lib/ossl-modules
```

C/C++ 应用通过 `find_package(PQForge CONFIG)` 和 `PQForge::Crypto` 链接，也可使用 `pkg-config pqforge`。算法私有动态库随安装包部署；Provider 位于 `lib/ossl-modules`，通过相对 RPATH 查找核心库。EVP 示例只链接 OpenSSL，见 [Provider](provider.md)。

重新配置会移除构建目录内取消选择的模块。已有安装前缀中的旧文件需按旧安装清单卸载，或改用新的前缀。来源与源码交付记录见 [vendor](../../vendor/README.md) 和 [交付验收](../../tests/results/source-delivery.json)。

## 验证与性能

```sh
cmake -S . -B /tmp/pqforge-asan -DCMAKE_BUILD_TYPE=Debug \
  -DPQFORGE_LEVELS=128 -DPQFORGE_SANITIZE=ON
cmake --build /tmp/pqforge-asan --parallel 4
ctest --test-dir /tmp/pqforge-asan --output-on-failure
python3 tools/performance.py selected \
  --build-dir /tmp/pqforge-selected --samples 30
```

CTest 根据实际构建生成测试。全候选正常流程和 KAT 的验证口径见 [NGCC](ngcc.md#验证与-kat)，采样与数据发布见 [性能采集](performance-collection.md)。


## 内存采集工具

macOS ARM64 的内存采集复用官方模块构建器和核心库，使用 Apple Clang 构建堆与栈探针。
按构建、校准、尺寸读取和采集顺序执行；命令与依赖见 [内存采集说明](memory-collection.md)。
