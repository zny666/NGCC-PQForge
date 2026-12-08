# TRINE AArch64 覆盖层

[English](README-en.md)

全部六个参数保留 ICCS SM3 实现。`TRINE-256-Balanced` 和 `TRINE-256-ShortSig`
额外以素数域 4093 上维度 40 的精确 NEON 算术替换 `matrixmod.c`。

矩阵乘法将全部 40 个输出列保存在宽化累加器中，
连续载入右矩阵的每一行。矩阵向量乘法及其转置变体将输入验证与算术扫描融合。
线性组合使用 80 元素分块，待全部输入元素检查完后再存储输出。

规范点积上界为 `40 * 4092² = 669,778,560`，可放入无符号 32 位累加器。
使用 `4096 = 3 mod 4093` 三次折叠和一次掩码减法产生原始余数。
非规范输入的推测累加结果在标量回退执行前丢弃。
矩阵乘法和向量乘法为别名保留分阶段输出。
重叠线性组合保留参考的顺序行为。其他维度、计数和参数集使用标量实现。

每个参数目录携带字节完全一致的原始矩阵代码和头文件。
包装重命名四个私有标量回退函数，并保留其他矩阵 API。
生产映射未引入协议、序列化、拒绝循环或随机性改动。

`tests/component_test.py` 构建并验证两个参数变体。
验证将每个输出元素与任意精度整数 oracle 比较，
包括规范边界、非规范值、通用维度、零计数组合和重叠输出。
`tests/page_abi.c` 通过实际带类型的 void API 测试保护缓冲和别名。
`tests/abi_probe.S` 检查 AAPCS64 整数及 SIMD 被调用者保存寄存器，并包含故意破坏对照。

对于实际生产模块，将其 `sign-30.build.json` 传给 `--candidate-build-report`。
驱动绑定模块导出的矩阵函数，验证捕获的构建源码和模块摘要。
ASan/UBSan 检查使用独立插桩单独构建。

```sh
python3 vendor/ngcc-opt-aarch64/sign-30/tests/component_test.py build \
  --candidate-build-report /absolute/build/sign-30.build.json \
  --output /absolute/cache/trine-components
python3 vendor/ngcc-opt-aarch64/sign-30/tests/component_test.py validate \
  --output /absolute/cache/trine-components
python3 vendor/ngcc-opt-aarch64/sign-30/tests/component_test.py memory \
  --output /absolute/cache/trine-components
```

仅在其他计算工作空闲时运行 `measure`。
它记录三个批次、每批 30 样本，交替标量/候选顺序，
使用相同校准重复次数，并对照 oracle 检查每个输出。
组件测量与完整算法验收及主端到端性能表分开。

仓库外保留的组件结果包含全部八行、1,440 个原始样本和验证收据。
改变的 256 参数各通过三条严格 KAT 记录；
两个 128 参数各通过十条记录。
两个 512 KAT 运行和新端到端测量仍待完成。
