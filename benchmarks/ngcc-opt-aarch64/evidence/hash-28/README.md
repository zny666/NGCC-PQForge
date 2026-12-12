# XRH-1（hash-28）完整哈希优化

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| XRH-1-1024 | 1.19x | 90 |
| XRH-1-512 | 2.60x | 90 |
| XRH-1-768 | 1.40x | 90 |

采用实现覆盖 `XRH-1-512`、`XRH-1-768`、`XRH-1-1024`。接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-28/implementation.json) 定义，汇编入口为 [asm/xrh.S](../../../../vendor/ngcc-opt-aarch64/hash-28/asm/xrh.S)。

## 优化方法

将 EDMC 中的两段九轮变换内联到原有吸收流程，供编译器减少函数调用、状态存储与重载。保留原提交的 S-box、MDS、轮常量、轮次、容量反馈、完整 `volatile` 初始状态快照、填充、非整字节处理与挤出规则。

挤出阶段保留独立的十八轮入口。全部展开、SIMD 状态布局、手工 GPR 轮变换和短位移指令候选均未采用；最终采用的是保留循环的跨函数内联。`asm/xrh.S` 封装原有公开轮入口，收益来自 EDMC 的内联，而非该跳转指令。

## 完整流程性能

Apple M4 Pro/macOS，单线程、未硬绑核，两侧均使用 `QOS_CLASS_USER_INITIATED`。编译条件为 Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`；完整模块按 AArch64 构建工具加入目标 ISA 与系统兼容配置。

通过公共 NGCC 哈希 API，对 56 字节消息进行同进程交替配对测试。每侧固定 **90 组**，每组调用完整哈希 **262144 次**，组耗时除以调用数得到单次耗时；计时覆盖完整吸收、置换、填充及挤出。全部组均保留，没有剔除样本或额外预热。以下耗时单位为 ns/次。

| 参数 | Wall 参考均值 | Wall 采用均值 | 均值耗时下降 | Wall 参考中位数 | Wall 采用中位数 | 中位数耗时下降 |
|---|---:|---:|---:|---:|---:|---:|
| XRH-1-512 | 252.617245 | 249.101215 | 1.391841% | 252.111197 | 248.755215 | 1.331151% |
| XRH-1-768 | 738.583581 | 729.067815 | 1.288380% | 737.195412 | 727.035601 | 1.378171% |
| XRH-1-1024 | 1953.729773 | 1934.985154 | 0.959427% | 1950.926224 | 1932.413101 | 0.948940% |

| 参数 | Process CPU 均值耗时下降 | Process CPU 中位数耗时下降 |
|---|---:|---:|
| XRH-1-512 | 1.455997% | 1.361082% |
| XRH-1-768 | 1.332641% | 1.395647% |
| XRH-1-1024 | 0.954823% | 0.933967% |

收益幅度较小，适用范围为上述消息长度、平台与构建条件。三组参数的 Wall 和 Process CPU 均值、中位数均取得正收益。最终逐操作统计见[完整 CSV](../../comparison.csv)。

## 输出检查与复现

[配对测量工具](../../../../tools/benchmark_xrh_paired.c)复用 [NGCC 测量工具](../../../../tools/ngcc_runner.c)的公共 API 调用、哈希输出检查及结果写入逻辑。每组比较参考与采用实现的确定性输出摘要，三个参数各 90 组均通过；本轮验证范围为完整哈希测量工具内置输出检查。

先构建参考模块和采用模块，再编译并运行工具：

```sh
clang -O2 -Iinclude -Itools tools/benchmark_xrh_paired.c \
  -L/path/to/pqforge/lib -lpqforge -Wl,-rpath,/path/to/pqforge/lib \
  -o /path/to/cache/benchmark-xrh
/path/to/cache/benchmark-xrh reference.so optimized.so \
  /path/to/cache/reference.json /path/to/cache/optimized.json 0
```

最后一个参数为配对起始顺序 `0` 或 `1`。工具每侧固定 90 组，JSON 保留 Wall/Process CPU 原始组耗时、调用数、归一化耗时和输出摘要。

完整样本、实际执行工具、构建记录、源码与模块摘要保存在工作区外：

`<cache>/pqforge-arm-optimization/niike-xrh-current/xrh90/`

采用模块构建记录位于同级 `xrh-external-report/`，模块位于 `xrh-external-build/`。

| 参数 | 采用模块 SHA-256 |
|---|---|
| XRH-1-512 | `ff0ce91dd7ed9df931acd5348436b867a86cfe905f4268dd014ccb3fd1ab0865` |
| XRH-1-768 | `2e488cfa450b492cd5d859a591461951ac25fe902c80033310f1b84b33475c81` |
| XRH-1-1024 | `42950981cde30c0399552cb7b04afc62f104c4e8583a8fc9e5f1d6faa0f32c5b` |

三个参数的采用 C 源文件内容相同，SHA-256 均为 `9bd947f443e73ac669f8dd6bd9448b0ed665eefd83626e943d8b770b58c32427`；参数差异由共享参数头文件提供。汇编文件 SHA-256 为 `f1ad00ff02cde047fb04411d4a52b79abf5ffcfb00a5130774065a6057f5edea`。完整输入摘要见构建记录。

本算法证据目录仅发布 README。
