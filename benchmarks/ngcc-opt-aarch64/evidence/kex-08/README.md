# NIIKE（kex-08）组件优化

本轮单独优化 `NIIKE-lv128` 的扩域乘法 `fp2_mul`。源码为 [fp2_mul128.c](../../../../vendor/ngcc-opt-aarch64/kex-08/components/fp2_mul128.c)，组件测量工具为 [benchmark_niike_fp2_mul128.c](../../../../tools/benchmark_niike_fp2_mul128.c)。

## 改动范围

保留原有三次 Montgomery 乘法的扩域乘法公式、radix-52 表示、模 `2p` 的惰性归约和参数顺序。把该组件调用的两次加法、三次乘法和三次减法放入同一编译单元，并对这些内部操作使用 Clang `always_inline`，消除外部调用和内部乘法调用。

[radix52.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/components/radix52.inc) 是提交源码 `NIIKE-lv128/gf/fp.c` 在 `// Modular squaring` 前的原样摘录，保留原作者及许可证声明。其算术代码未改动。组件使用独立入口 `pqf_niike_fp2_mul128`，当前接入与测试范围限于此组件。

## 组件性能

Apple M4 Pro/macOS，单线程、未绑核，Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`。同进程、同输入交替测量，每侧固定 **12 组**；每组调用组件 1024 次，按总耗时除以 1024 得到单次耗时。输入覆盖多个不同域元素，输出在每组后比较。

| 时钟 | 统计量 | 参考实现 ns/次 | 组件实现 ns/次 | 耗时下降 |
|---|---|---:|---:|---:|
| Wall | 均值 | 212.497 | 191.193 | 10.026% |
| Wall | 中位数 | 208.619 | 188.049 | 9.860% |
| Process CPU | 均值 | 213.298 | 191.488 | 10.225% |
| Process CPU | 中位数 | 208.984 | 188.477 | 9.813% |

以上为扩域乘法组件收益。整协议性能表继续保存此前已采用的结果，本轮组件数据单独记录于此。

## 输出检查与测试范围

测量工具比较 1024 对输入的逐 limb 输出，包含零、普通域元素、`p-1` 和惰性代表 `2p-1`。另外比较 3072 个原地及相同操作数场景：`out == a`、`out == b`、`out == a == b`。所有输出均与参考实现逐字节相同，12 组测量后的完整输出数组也全部相同。

本轮完成组件输出检查及性能测试。NIIKE 全协议测量已停止；lv256 的未完成运行和此前较大范围的融合候选保留在工作区外缓存。当前结果的验证范围为 `NIIKE-lv128/fp2_mul`。

## 复现

先构建参考 `NIIKE-lv128` 模块，然后在 macOS 上执行：

```sh
work=$(mktemp -d)
reference=/path/to/libNIIKE-lv128.so
clang -O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing -dynamiclib \
  vendor/ngcc-opt-aarch64/kex-08/components/fp2_mul128.c \
  -o "$work/component.dylib"
clang -O2 -std=gnu11 tools/benchmark_niike_fp2_mul128.c \
  -o "$work/benchmark"
"$work/benchmark" "$reference" "$work/component.dylib" "$work/raw.json"
```

工具固定 12 组配对测量，仅调用扩域乘法组件。退出码 0 表示输出检查通过且结果文件写入完成；JSON 保存原始批次 Wall/Process CPU 耗时和调用数。

完整样本、实际测量工具、构建命令及源码／模块摘要保存在：

`/Users/bytedance/Library/Caches/pqforge-arm-optimization/niike-xrh-current/fp2-mul128/`

本目录仅发布 README。
