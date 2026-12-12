# GreatWall（sign-13）AArch64 优化证据

[English](README-en.md)

## 端到端结果

[最终 CSV](../../comparison.csv) 保存当前采纳实现的逐操作耗时与样本数，单位为 µs。

逐参数端到端均值收益，相对同平台**无优化参考基线**，为分量均值之和的精确比值（逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）。N 为优化侧样本数。

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| GreatWall128f | 1.21x | 9 |
| GreatWall128s | 1.46x | 9 |
| GreatWall192f | 2.40x | 9 |
| GreatWall192s | 2.65x | 9 |
| GreatWall256f | 3.20x | 9 |
| GreatWall256s | 2.59x | 9 |
| GreatWall512f | 1.61x | 9 |
| GreatWall512s | 0.92x | 9 |

采纳评估中，八个参数的完整流程 WALL 均值与中位数均达到冻结采用实现的 1.5 倍以上。该分母为任务开始时已采用的 AArch64 优化源码，而非上表所用的无优化参考基线；双方通过同一构建工具重新构建；逐项结果来自独立参数的三批配对测量，每批每侧三个样本，共每侧九个样本。

## 优化方法

- 有限域乘法：以 PMULL 替换软件逐位 carryless multiply，覆盖 OWF 二次约束和 VOLE 通用哈希；GF(2^512) 按原模多项式 `x^512 + x^8 + x^5 + x^2 + 1` 逐字折叠归约。
- 批量哈希：将四个独立消息映射到 SM3 四路压缩 lane，保留 XOF 计数器、填充、长度编码和输出截断。短消息使用 128 字节内嵌缓冲，长消息保留动态扩容。
- 挑战搜索：每批生成四个连续计数器对应的挑战，严格按原标量顺序检查并返回首个接受结果，保留计数器回绕处理。
- VOLE 密钥展开：128/192/256 位 AES 采用 AESE SubWord 与逐字 XOR，直接写入轮密钥；保留自定义 512 位密钥展开公式。原硬件 AES/Rijndael 加密路径继续使用。

这些方向由 128f、192s、128s、512f/512s 的本机调用栈采样定位。签名和验签共同路径是优化重点。

接入配置见 [implementation.json](../../../../vendor/ngcc-opt-aarch64/sign-13/implementation.json)。各参数使用候选内的 `glue/<parameter>/preinclude.h`，按 `block.h`、`polynomials.h`、`hash.h` 顺序接入；配置使用相对包含目录。ISA 要求为 `FEAT_SHA3`、`FEAT_AES`、`FEAT_PMULL`。

## 完整流程结果

完整流程耗时为同一样本的 KeyGen、Sign、Verify 耗时之和；加速比为基线耗时除以候选耗时。资格判定使用 WALL 两种统计量。

| 参数 | 每侧样本 | WALL 均值加速比 | WALL 中位数加速比 |
| --- | ---: | ---: | ---: |
| GreatWall128f | 9 | 2.9495x | 2.8685x |
| GreatWall128s | 9 | 1.7344x | 1.8273x |
| GreatWall192f | 9 | 3.8784x | 3.8806x |
| GreatWall192s | 9 | 1.9709x | 2.0383x |
| GreatWall256f | 9 | 5.0931x | 5.0671x |
| GreatWall256s | 9 | 2.1308x | 1.9091x |
| GreatWall512f | 9 | 6.0103x | 6.4050x |
| GreatWall512s | 9 | 3.0907x | 2.8988x |

平台为 Apple M4 Pro/macOS，单线程串行测量，未硬绑核，消息为 56 字节。计时器为 `CLOCK_MONOTONIC_RAW`；构建、原生差分和测量均使用 `quiet_command --cores 4 --duty 1`，无嵌套包装。编译沿用构建工具的 `-O2`、`-fno-strict-aliasing` 和 AArch64 crypto/SHA3 选项。

## 验证与冻结

最终整组冻结后重新构建八个模块，并执行聚焦差分：四种 carryless limb 乘法、512 位归约和乘法、每参数 64 组完整 AES 轮密钥、99 组四消息 XOF 长度组合，以及一个固定种子的完整公钥、私钥、签名字节对照。全部通过。配对测量使用内置公开验证，包括正常验签、篡改消息拒绝及双方公开输出校验和一致性。

整组文件 SHA-256：
`27aba1ae58cb09c8ef1a2e81eaf89305c3a8af3bdb1efc9a82005d252c32048b`

编译输入闭包 SHA-256：
`f1c49268acb2cf1275d95bc7f5bedcf4743813aafcac7239c2278d20768fe6f7`

所有新增源码均为采用路径；试验构建与原始材料保存在外部缓存。冻结后源码组任何文件变化均需重新构建、差分和正式测量。

## 证据入口

本组测量输出保存在外部缓存。缓存根目录：

`<cache>/pqforge-arm-optimization/relative-1p5-batch2-20261207/greatwall/`

- `parent-confirmation.json`：八项结果、逐参数收据、模块摘要与独立复算。
- `freeze.json`：整组全部文件摘要与源码清理记录。
- `baseline-build/sign-13.build.json`、`final-build/sign-13.build.json`：双方编译输入、选项与模块摘要。
- `final-diff-execution.json`、`final-diff.json`、`final-diff.log`：实际差分命令、脚本摘要、日志、退出码和逐参数结果。
- `final/<parameter>/receipt.json`：三批配对收据及原始 WALL/CPU 样本摘要。
- `profile/`：热点调用栈采样。
