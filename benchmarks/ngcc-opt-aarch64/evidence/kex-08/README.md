# NIIKE（kex-08）完整协议与算术优化

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| NIIKE-lv128 | 1.22x | 9 |
| NIIKE-lv256 | 1.05x | 9 |

采用实现覆盖 `NIIKE-lv128`、`NIIKE-lv256`。参数接入由 [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-08/implementation.json) 定义。

## 采用方法

- 字段运算：保留提交的 radix-52/radix-57、Montgomery 算术、惰性归约与固定指数链。lv128 将乘法、平方与指数链内部操作内联，保留重复平方循环；lv256 单独内联平方，并为扩域运算提供同编译单元的乘法、平方与小型字段操作。
- NEON 汇编：`asm/select.S` 使用 128 位向量实现两档 `fp2_select` 以及 lv256 的 `fp_select`。保留掩码的符号扩展语义；可能被后续存储覆盖的移位重叠输入转入逐 limb 路径。分支只依赖地址布局，选择操作仍使用掩码。
- 编解码：`codec.inc` 直接拼接 64 位字，保留原有 Montgomery 转换、规范性判断和无效输入掩码。重叠解码转入原提交入口。
- 扩域开方：从 Montgomery 归约后的最低 limb 提取奇偶位，省去完整编码。`fp2_batched_inv` 保留原有前缀积和零元素语义，用滚动逆值减少临时数组和复制。
- `bundlefp2_inv`：将每个扩域元素的范数映射到 Fp，通过前缀积共享一次 Fp 求逆，再以各自范数的逆重建实部和负虚部。范数批量求逆需要一次求逆和 `3n-3` 次乘法；另有计算范数及重建结果的运算。零范数以掩码暂时置一，最后独立恢复零；长度一保留原求逆路径。
- 曲线运算：融合每个 bundle lane 的 `bundlexDBLv2`、`bundlexADD`、`bundlexDBLADD`，保留各 lane 内提交的操作数顺序，删除双加倍加法中的重复加法。移位重叠调用转入 `curve_reference.c` 中的原提交入口。

源码位于 [采用实现目录](../../../../vendor/ngcc-opt-aarch64/kex-08)。

## 完整协议性能

Apple M4 Pro/macOS，Clang `-O2 -fPIC -std=gnu11 -fwrapv -fno-strict-aliasing`，AArch64 构建另加入目标 ISA 与 macOS 兼容配置。单线程、未硬绑核，`QOS_CLASS_USER_INITIATED`。最多同时运行四个单线程测量进程。
公共 NGCC API 同进程、相同种子交替配对，每档每侧固定 **9 个完整协议样本**，无预热、无剔除。参考侧为已发布参考模块；CSV 明细单位为 ms。

| 参数 | Wall 参考均值 | Wall 采用均值 | 均值下降 | Wall 参考中位数 | Wall 采用中位数 | 中位数下降 |
|---|---:|---:|---:|---:|---:|---:|
| NIIKE-lv128 | 8784.379417 | 7175.569551 | 18.314440% | 8752.311291 | 7194.551625 | 17.798266% |
| NIIKE-lv256 | 147293.320023 | 136342.261333 | 7.434864% | 147263.598916 | 136311.730166 | 7.436915% |

| 参数 | Process CPU 均值下降 | Process CPU 中位数下降 |
|---|---:|---:|
| NIIKE-lv128 | 18.477341% | 18.337362% |
| NIIKE-lv256 | 7.434243% | 7.486697% |

`complete_protocol` 从双方初始化前计时至双方派生结束，覆盖完整流程。CSV 的 `end_to_end` 直接使用该实测值；其余分步操作及完整协议行均保存，统计汇总时不再把完整协议与分步耗时相加。完整协议和分步统计见[完整 CSV](../../comparison.csv)。

## 字段组件性能

两档参数各 21 项组件，每侧固定 9 组。CSV 明细单位为 ns/次，相对同一已发布参考模块。原地开方、求逆的计时含输入复制；组件收益不能相加或直接视作完整协议收益。

[逐参数明细 CSV](../../details/kex-08-field-operations.csv) — 42 行，保留原表数值与精度。

部分短小操作出现回退，采用结论由完整协议配对结果决定。

## 编解码、曲线与批量求逆

集成后的完整模块与同一参考模块配对，均为每侧 9 组。编解码每组 65536 次，曲线每组 4096 次；批量求逆每组 1024 个输入批次，计时包含输入复制。

[逐参数明细 CSV](../../details/kex-08-batches.csv) — 32 行，保留原表数值与精度。

## 输出检查与验证范围

- 每项字段组件比较 1024 对输入及 3072 个原地/同操作数场景，包含零、`p-1`、`2p-1`；逐 limb 输出与参考相同。
- 两档 `fp2_select` 另比较 5324/27436 个移位重叠和非规范掩码场景，完整缓冲区相同。
- 编解码各 1024 个输入，包含零、全一、每个单比特编码，以及 578 个移位重叠场景；字节输出、解码 limb 与有效掩码均相同。另比较每档 7 个边界编码，包含 `p-1`、`p`、`p+1`、`2p-1`。
- 三项曲线操作各在批长 1 和 13/14 比较 256 个别名布局，逐字节相同。另在每档比较 192 个移位重叠布局，完整缓冲区相同；附加验证记录见缓存中的 `shifted-curves.json`。
- `fp2_batched_inv` 分别在批长 1、5、16、64、65/70 各比较 1024 个输入批次，包含零因子，逐 limb 相同。
- `bundlefp2_inv` 分别在批长 1、5、13/14 各比较 1024 个输入批次，包含零元素。该代数变换可能产生相差 p 的惰性代表，因此比较规范 `fp2_encode` 输出。探索阶段另做每档 3072 次检查，原始 limb 存在差异，规范编码差异为零。
- 另以 Python 整数域独立验证 lv128/lv256 的 2432/2560 个逆元结果：非零输入与输出相乘应为 `1+0i`，零输入应映射为零。覆盖全零批次与 `p-1` 边界，全部通过；记录见 `inverse-math.json`。
- 完整协议全部 9 对样本通过双方共享秘密一致性和参考/采用双方公开输出摘要比较；lv256 的三个分块按全局种子索引 0–8 合并，采用同一冻结模块。

本轮验证包括上述组件与完整协议工具内置检查；未额外运行完整 KAT、ABI 或模型测试套件。

## 未采用候选

测过手写 AArch64 Montgomery 乘法/平方（`mul`/`umulh` 与进位链）、小 radix NEON 扩域乘法、全展开指数链、不同卷积/拆分调度和单纯按 lane 融合。手写 Montgomery 与小 radix NEON 乘法在本平台出现明显回退，单纯 lane 融合也未稳定改善；最终只采用配对验证有益的组合。探索结果保存在 `niike-components/asm-results.json`、`simd-results.json`、`curves/` 等缓存中，未混入最终完整协议样本。

## 复现与摘要

完整协议工具为 [benchmark_niike_paired.c](../../../../tools/benchmark_niike_paired.c)，字段/编解码/曲线/批量工具分别为 `tools/benchmark_niike_{components,codec,curves,batch}.c`。

```sh
clang -O2 -Iinclude -Itools tools/benchmark_niike_paired.c \
  -L/path/to/pqforge/lib -lpqforge -Wl,-rpath,/path/to/pqforge/lib \
  -o /path/to/cache/benchmark-niike
/path/to/cache/benchmark-niike reference.so optimized.so \
  /path/to/cache/reference.json /path/to/cache/optimized.json 0 0 9
```

最后三个参数为起始顺序、全局样本起点和样本数量。种子使用全局索引，工具每完成一对即保存原始 Wall/CPU 测量与公开输出摘要。构建记录包含实际串行 `make -B -j1` 命令、源码快照、编译选项和全部输入摘要。

工作区外缓存根目录：
`<external-evidence-cache>/niike-xrh-current/`。

- `niike-upper-build/`：冻结源码、完整构建记录和最终模块。
- `niike-components/upper-final/`：全部最终组件样本、输出检查、编译记录和摘要。
- `niike-upper-complete9/`：最终完整协议样本与每个分块的命令/来源记录。
- `published-summary.json`：完整协议与各分步的 Wall/CPU 均值和中位数。

| 参数 | 采用模块 SHA-256 |
|---|---|
| NIIKE-lv128 | `4e9b7176fc01e917d041175f79897bc54e0ce942bef5a77549ea9979e10fcc6a` |
| NIIKE-lv256 | `377a8bc34e63c81a89101633e64ac3f45757cd0d299ec0c129e4480d9d894339` |

| 参数 | 已发布参考模块 SHA-256 |
|---|---|
| NIIKE-lv128 | `676ac272ec4dd1c95f86c19d306a67b7024accd8dba31fd7bbdb34932afb58d2` |
| NIIKE-lv256 | `0aa54d50e4f6c4f38c9926515980a20b9061e730b7b42471c2abe4f8cbc3c522` |

| 接入输入 | SHA-256 |
|---|---|
| [select.S](../../../../vendor/ngcc-opt-aarch64/kex-08/asm/select.S) | `2dd7171632cba11d0b59131b9abb540ac340831e8b61bef0f7cf99937ef20b68` |
| [bundle_arithmetic.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/bundle_arithmetic.inc) | `53a1d352ae456b2d058d05ee50d22d13127ad042886de680cd14fb47262d30e2` |
| [bundle_fused.c](../../../../vendor/ngcc-opt-aarch64/kex-08/bundle_fused.c) | `29c3ae5ca41997add3c09dec014b8590928e9f4d6c8e2b028975a18ae0bc1c5a` |
| [codec.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/codec.inc) | `3ef290412247a5c133600a3cedab6627e3a441158e596670b358d728330de2c2` |
| [fp2_mul128.c](../../../../vendor/ngcc-opt-aarch64/kex-08/components/fp2_mul128.c) | `1a70decb79e372577e03fd5fb06962a37959d73132d78bbf5e60abf2248f3393` |
| [radix52.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/components/radix52.inc) | `bb9e8e687e05841005bc87d1ff49a41f0237b22521875bb179306b0896c489d5` |
| [curve_arithmetic.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/curve_arithmetic.inc) | `9d65ec93b6c6d6badd056910465d7b9ec1ebe8dc73f541c642398b083ba9c8a5` |
| [curve_reference.c](../../../../vendor/ngcc-opt-aarch64/kex-08/curve_reference.c) | `1b922d2ae8e5c77e57e704ca426b71f2d298079322e01999e029b97efa599136` |
| [field128.c](../../../../vendor/ngcc-opt-aarch64/kex-08/field128.c) | `563fd47e64590f64e9e00f45f011ce2ef790ebca1ede2ff13d4b8409934c8f7c` |
| [field256.c](../../../../vendor/ngcc-opt-aarch64/kex-08/field256.c) | `d3d75b2401236e75d0e4db3c5d072df838022fdc6b6dc90ec7f7206e21f48b63` |
| [fp2_arithmetic.inc](../../../../vendor/ngcc-opt-aarch64/kex-08/fp2_arithmetic.inc) | `4cce1fc053b25dd5a31c035011bc1da51532af9e7c5585b04c4fb1758653d474` |
| [fp2_fused.c](../../../../vendor/ngcc-opt-aarch64/kex-08/fp2_fused.c) | `110165d8fb3fb5fbdeb5c47349c8a47d788a8663560b6f43ebbf4448fd5d1dd5` |
| [implementation.json](../../../../vendor/ngcc-opt-aarch64/kex-08/implementation.json) | `8cdeb23fbe598d0c37f73233429fa97c8b3b33157d628f66936f674023e306ec` |

本算法证据目录仅发布 README。
