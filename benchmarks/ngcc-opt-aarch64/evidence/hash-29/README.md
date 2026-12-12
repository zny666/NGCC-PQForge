# XRH-2（hash-29）完整哈希优化

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| XRH-2-1024 | 1.15x | 90 |
| XRH-2-512 | 2.43x | 90 |
| XRH-2-768 | 1.51x | 90 |

覆盖 `XRH-2-512`、`XRH-2-768`、`XRH-2-1024`。[接入清单](../../../../vendor/ngcc-opt-aarch64/hash-29/implementation.json)定义逐参数源文件；[采用源码](../../../../vendor/ngcc-opt-aarch64/hash-29/)保留公开接口。

## 实现方法

将十八轮置换内联到 Davies–Meyer 状态反馈路径，减少函数调用、状态存储和重载。保留提交的 S-box、MDS、轮常量、轮次、完整 `volatile` 初始状态快照、填充、非整字节处理和挤出规则。反馈始终作用于全部二十个状态字。

`asm/xrh.S` 是公开 `XRH1280` 的 AArch64 跳转入口，收益来自 C 置换与调用路径的内联。逐参数选择如下：

| 参数 | 采用路径 |
|---|---|
| XRH-2-512 | 反馈与吸收路径内联；挤出使用独立置换入口 |
| XRH-2-768 | 反馈内部内联；反馈 XOR 与最终状态写回融合 |
| XRH-2-1024 | 反馈内部内联；挤出使用独立置换入口 |

## 完整 Hash 配对性能

Apple M4 Pro/macOS，Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`，目标 ISA 与系统兼容选项见构建收据。单线程、未硬绑核，两侧相同的 `QOS_CLASS_USER_INITIATED`，参数串行测量。

公共 NGCC API 对 56 字节消息进行同进程交替配对。每个参数每侧固定 90 组，每组执行 262144 次完整 Hash，组耗时除以次数得到单次耗时。计时覆盖吸收、置换、填充与挤出，全部样本保留，无额外预热。下表单位为 ns/次。

| 参数 | Wall 参考均值 | Wall 采用均值 | 均值下降 | Wall 参考中位数 | Wall 采用中位数 | 中位数下降 |
|---|---:|---:|---:|---:|---:|---:|
| XRH-2-512 | 251.504644 | 250.565919 | 0.373244% | 250.976086 | 250.349998 | 0.249461% |
| XRH-2-768 | 729.795632 | 727.651794 | 0.293759% | 728.674810 | 726.033133 | 0.362532% |
| XRH-2-1024 | 1951.525688 | 1941.481221 | 0.514698% | 1949.406385 | 1940.790495 | 0.441975% |

| 参数 | CPU 均值下降 | CPU 中位数下降 |
|---|---:|---:|
| XRH-2-512 | 0.370944% | 0.424348% |
| XRH-2-768 | 0.267300% | 0.339919% |
| XRH-2-1024 | 0.481799% | 0.405163% |

收益范围为本机、该编译条件与 56 字节消息。Overview 使用历史参考均值，本节使用同轮配对参考测量，两种倍数的采样条件不同；优化结论以本节配对收益为准。[完整 CSV](../../comparison.csv)保存采用侧全部统计，`hash` 与 `end_to_end` 使用同一组实测值。

## 正确性与边界验证

三个参数的冻结完整 KAT 全部通过。差分测试逐字节比较参考与采用模块，覆盖 0–24 的全部合法轮区间、256 种重复字节、1280 个单比特状态、随机状态，以及未对齐状态地址；完整缓冲区守卫保持不变。完整 Hash 覆盖空消息、非整字节、rate 前后边界、多块与 32768-bit 消息，以及多种输出长度。输入缓冲区保持不变。

| 参数 | 置换场景 | 完整 DM 场景 | 完整 Hash 场景 | ABI 调用 |
|---|---:|---:|---:|---:|
| XRH-2-512 | 2885 | 1024 | 2620 | 6 |
| XRH-2-768 | 2885 | 1024 | 2595 | 6 |
| XRH-2-1024 | 2885 | 1024 | 2595 | 6 |

ABI 探针检查 x19–x29 与 v8–v15 的低 64 位；覆盖公开置换、DM 与 Hash 入口。ASan+UBSan 构建每参数另执行 10240 个完整 Hash、2048 个置换及 2048 个 DM 场景，全部通过。正式测量每参数 90 对公开输出摘要均相同。

## 未采用候选

修复了旧 NEON 候选在 Mach-O 下的常量寻址错误，完成原生编译、差分、守卫与 ABI 验证。该候选完整 Hash 耗时约为参考的 2.2 倍，未采用。固定三轮循环也未在三个参数上取得一致收益。各筛选结果保存于缓存，未混入正式样本。

## 复现与收据

[配对工具](../../../../tools/benchmark_xrh_paired.c)复用 [NGCC runner](../../../../tools/ngcc_runner.c)的完整 API 与输出检查。

```sh
python3 tools/arm_optimization.py build --id hash-29 \
  --work /path/to/cache/work --output /path/to/cache/build \
  --module-root /path/to/cache/modules --jobs 1
clang -O2 -Iinclude -Itools tools/benchmark_xrh_paired.c \
  -L/path/to/pqforge/lib -lpqforge -Wl,-rpath,/path/to/pqforge/lib \
  -o /path/to/cache/benchmark-xrh
/path/to/cache/benchmark-xrh reference.so optimized.so \
  /path/to/cache/reference.json /path/to/cache/optimized.json 0
```

最后一个参数为交替起始顺序 `0` 或 `1`。JSON 保存两类时钟的原始组耗时、归一化值、重复数与输出摘要。构建记录保存源码快照、全部输入摘要和实际命令。

完整材料保存于工作区外 `<cache>/pqforge-arm-optimization/xrh2-complete-20261208/`：`final-report/`、`final-modules/`、`final-formal/`、`final-validation/`、`final-sanitizer/`。`formal.py`、`verify.py` 与 `sanitize.py` 保存实际执行步骤。

| 参数 | 参考模块 SHA-256 | 采用模块 SHA-256 |
|---|---|---|
| XRH-2-512 | `4b662609bd04453a6e51acf43c671fe2b5b67834576ccc35ae25552f73cf99bf` | `8bd421150502f23c94f3e541e554f25457db0ea1d0a50a55c4da26e6758a39b0` |
| XRH-2-768 | `c4f9a1d49bfea4f89aa02e380d0815a2a0cc6a4f0cb356d187f6dd4393cea0ad` | `c2891c823779618b8421dd9ea99ae2303e400f54a714d03210b40238fdf0433a` |
| XRH-2-1024 | `5525ef7c66c2014252c5a32e50b5faa227cab273445f3f676d94f7680e7a3c19` | `a7dcdd71e5be4d52d281b64b0d980d8aa5c6807f35ee859a33ecb7e203418c19` |

| 接入输入 | SHA-256 |
|---|---|
| [XRH-2-1024.c](../../../../vendor/ngcc-opt-aarch64/hash-29/XRH-2-1024.c) | `270bb8965d83605e0b8915d5b323cdebe2af218871dcca625aef80adc11ac20a` |
| [XRH-2-512.c](../../../../vendor/ngcc-opt-aarch64/hash-29/XRH-2-512.c) | `c77bf33420f2017bd1b3724fe64ac3ef9b906035ddc06a6954f6dddde2c1727e` |
| [XRH-2-768.c](../../../../vendor/ngcc-opt-aarch64/hash-29/XRH-2-768.c) | `dbe655bef38fb694ac98f3788efea9c9b2e1f54df0a14f15e0710ae5c6236838` |
| [xrh.S](../../../../vendor/ngcc-opt-aarch64/hash-29/asm/xrh.S) | `968512a92d341c7d8161b89cd1ab8e9e3cf9af4e8e5e1bd2b827a165e2343607` |
| [implementation.json](../../../../vendor/ngcc-opt-aarch64/hash-29/implementation.json) | `b36e88066457183ccb8c5b707bf121448ba83c51536f8432cc2a023813a29dc2` |

模块摘要用于标识本次实测对象；新构建以源码身份、API 与 KAT 结果验证。本算法证据目录仅发布中英文 README。
