# M-Cube 验证

[English](README-en.md)

汇编在两个交替寄存器组中保留完整 1536 位状态。
寄存器参数编码行交换和半部交换；独立非线性行共享交错调度。
REV16 处理半字内八位旋转，SHA3 EOR3 合并三输入 XOR。
左列和右列映射保留各自不同的输出方程。
公开挤出在最后摘要块后省略变换，因为私有状态此时被丢弃。

三个参数均通过公开哈希位长/边界/对齐差分、各 384 次九轮原语比较、
各 120 次 API 宽度与重叠检查及全部冻结 KAT 族。
每个模块和独立编译的纯 NEON 原语通过 3,072 次独立全状态比较、
24 次寄存器保持探测和 48 次保护页边界检查。
oracle 覆盖两个方向、轮数 -1 至 32 及全部十六个偏移。
它保留参考逆变换的 `AddConstant(i+9)` 契约，不使用通用正逆恒等关系作为正确性 oracle。

两次独占测量使用 56 字节消息、256 次哈希重复、30 样本和三个交替批次，
512/768/1024 位相对冻结参考分别为 6.728/6.613×、5.108/4.961× 和 4.451/4.560×。
比较表采用第二次测量，归一化到单次哈希。
另一次 4096 字节、32 次重复、相同样本/批次数测量得到 3.632/3.590/3.545×。
相对保留前驱的直接配对测量在 56 字节下为 2.504/1.786/1.614×，
4096 字节下为 1.352/1.328/1.241×。
这些测量适用于被测的支持 SHA3 的 Apple arm64 主机。

标准清单要求 SHA3。`PQF_MCUBE_FORCE_NEON` 选择源码回退路径，
已使用 `-march=armv8-a` 编译并独立验证。
回退验证覆盖原语，不声明标准完整哈希构建可在缺少 SHA3 的处理器上运行。

在仓库根目录使用新输出路径复现：

```bash
BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization
CASE="$BASE/round2-resume/hash-17"
clang -O2 -fPIC -march=armv8-a -DPQF_MCUBE_FORCE_NEON -dynamiclib \
  vendor/ngcc-opt-aarch64/hash-17/asm/mastercube.S \
  -o "$CASE/new-core-neon.dylib"
python3 -B vendor/ngcc-opt-aarch64/hash-17/tests/validate.py \
  --build "$CASE/build-sha3-r2" --output "$CASE/new-validation" \
  --abi-probe "$BASE/round2-resume/sign-34/abi8.so" \
  --neon "$CASE/new-core-neon.dylib"
python3 -B "$BASE/round2-resume/full-kat.py" \
  --build "$CASE/build-sha3-r2/hash-17.build.json" \
  --output "$CASE/new-full-kat"
```

差分门禁使用仓库外战役缓存中的冻结参考模块和标量包装。
扩展轮数 oracle 包含未修改的仓库参考实现，并记录其源码摘要。
全部构建和测试完成后再进行独占性能测量。
失败构建、初始列映射不匹配和全部中间证据保留在仓库外缓存。
