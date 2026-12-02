# 按候选、参数和后端裁剪

根 CMake 可选择任意保留候选，各候选分别选择参数和已实现后端。Scloud+ 可完全关闭，scalar 也可完全关闭。注册表、Provider 算法列表、测试和安装规则按实际选择生成。

## CMake 变量

```sh
# 仅 Scloud+-128 的 NEON 后端，不编译 scalar 或 Frost
cmake -S . -B /tmp/pqforge-neon \
  -DPQFORGE_CANDIDATES=kem-35 \
  -DPQFORGE_KEM_35_PARAMETERS=128 \
  -DPQFORGE_KEM_35_BACKENDS=neon

# 仅 Frost 的 192/256 参数，不编译 Scloud+
cmake -S . -B /tmp/pqforge-frost \
  -DPQFORGE_CANDIDATES=kem-20 \
  '-DPQFORGE_KEM_20_PARAMETERS=192;256' \
  -DPQFORGE_KEM_20_BACKENDS=scalar

# 其他候选使用 NGCC 统一模块接口，各自选择提交参数名
cmake -S . -B /tmp/pqforge-reference \
  '-DPQFORGE_CANDIDATES=kem-01;hash-11' \
  -DPQFORGE_KEM_01_PARAMETERS=Aigis-enc1 \
  -DPQFORGE_HASH_11_PARAMETERS=Garnet_768
```

候选 ID 中的 `-` 换成 `_` 并转大写，即为变量名的一部分。例如 `sign-01` 对应 `PQFORGE_SIGN_01_PARAMETERS` 和 `PQFORGE_SIGN_01_BACKENDS`。列表使用分号，Shell 中应加引号。

| 配置 | 含义 |
|---|---|
| `PQFORGE_CANDIDATES` | 候选 ID 列表；`all` 选全部 119 个候选；空值选核心库 |
| `PQFORGE_<ID>_PARAMETERS` | 独立参数列表；空值用默认；`all` 选所选后端支持的全部参数 |
| `PQFORGE_<ID>_BACKENDS` | 独立后端列表；空值或 `auto` 使用可用默认后端 |
| `PQFORGE_SELECTION` | JSON 选择文件，整体替代上述候选与逐候选选择 |
| `PQFORGE_NGCC` | 是否构建通用 NGCC 加载器和 CLI；选 `reference` 模块时必须开启 |
| `PQFORGE_PROVIDER` | 是否构建 Provider；仅在选中已接入 Provider 的 KEM 时生成模块 |
| `BUILD_TESTING` | 是否生成测试程序与 CTest 用例 |

`scalar`、`neon`、`avx2` 对应当前 PQForge KEM 适配后端；`reference` 对应全部候选已有的 NGCC Reference_Implementation 模块。后端按实际能力验证：例如 Frost 尚无 NEON，AArch64 不接受 AVX2；未知候选、未知参数、未实现后端均报错。

当前 Scloud+ 适配后端支持五组 AES 参数；Frost 适配后端支持五组普通参数。这两者可用 `128` 等简写。其他候选用 Makefile 中的完整参数名，通过隔离工作目录查看：

```sh
python3 tools/build_selection.py --source vendor/ngcc \
  --work /tmp/pqforge-parameter-list --list-candidate kem-01
```

Scloud+ 的 SHAKE/SM3 参数、Frost 的 CC 参数可通过 `reference` 选择。

为兼容既有构建，未指定选择时仍构建已有的 Scloud+ 与 Frost 适配后端。`PQFORGE_LEVELS` 提供其默认参数列表，`PQFORGE_SIMD=OFF` 将 `auto` 限制为 scalar，`PQFORGE_FROST=OFF` 从默认候选中去掉 Frost。显式候选、参数和后端选择优先于这些默认设置。

## JSON 选择文件

[完整示例](../examples/build-selection.json) 中各候选独立指定参数与后端，也可省略 `parameters` 或 `backends` 使用默认值：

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
ctest --test-dir /tmp/pqforge-selected --output-on-failure
cmake --install /tmp/pqforge-selected --prefix /tmp/pqforge-install
```

JSON 中 `candidates: []` 或 CMake 的 `-DPQFORGE_CANDIDATES=` 可构建核心库；再加 `-DPQFORGE_NGCC=OFF` 可关闭通用模块加载器。没有选中适配 KEM 时，注册表为空，Provider 不生成。

## 构建与安装结果

解析后的精确选择保存在构建目录的 `generated/selection.json`，安装到 `share/pqforge/selection.json`。适配后端动态库位于构建目录的 `lib/`。NGCC 模块只编译选中的参数，位于 `modules/<id>/lib/`，安装到 `lib/pqforge/modules/<id>/lib/`：

```sh
/tmp/pqforge-selected/pqforge list
/tmp/pqforge-selected/pqforge ngcc list /tmp/pqforge-selected/modules
/tmp/pqforge-selected/pqforge ngcc test \
  /tmp/pqforge-selected/modules/kem-01/lib/libAigis-enc1.so
```

NGCC 模块保持其现有 KEM、签名、密钥交换或哈希 C 接口，通过 `pqforge ngcc` 或通用 NGCC 加载 API 使用。选择 `reference` 不会自动增加对应 EVP 算法。

参考模块在构建目录的隔离工作目录中编译，源码快照不写入构建产物。重新配置同一构建目录时，已取消选择的算法动态库会移除；安装规则只部署当前选择。若安装到已有前缀，旧安装文件仍需按旧安装清单卸载，或使用新的前缀。

源码快照仍完整保留并校验来源摘要；这里裁剪的是构建和安装产物。NGCC 参考模块目前使用宿主原生工具链，跨架构配置会明确报错。完整参数 KAT 的既有受限状态仍按验证证据记录。

独立批量构建工具也接受相同 JSON 文件：

```sh
python3 tools/build_ngcc.py --source vendor/ngcc \
  --selection /path/to/reference-selection.json \
  --work-dir /tmp/pqforge-reference-work \
  --output /tmp/pqforge-reference-reports \
  --module-output /tmp/pqforge-reference-modules
```

此命令只处理配置里的 `reference` 后端；适配后端由 CMake 构建。

## 性能采集

裁剪构建可直接运行 `python3 tools/performance.py selected --build-dir <构建目录> --samples 30`，采集本次选择的候选、参数与实际后端。`--build-dir` 也支持安装前缀；`--backend` 可进一步选择 reference、scalar、neon 或 avx2。参考子集会自动生成并安装模块清单，关闭 Provider 时继续支持 native 和 reference。用法与结果范围见 [性能采集](performance-collection.md)。
