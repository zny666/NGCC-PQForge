# Duet 验证

[English](README-en.md)

960 位和 1920 位置换在各轮之间将状态保存在寄存器中。
1920 位线性层通过 lane 交换合并成对的循环 XOR 项。
EOR3 合并布尔项；XAR 融合 64 位线性旋转。以 `R_k` 表示左旋，
后者计算 `R_i(X ^ R_21(X ^ R_22(X)))`，等价于
`R_i(X) ^ R_(i+21)(X) ^ R_(i+43)(X)`。
清单要求 AdvSIMD 和 FEAT_SHA3。

两个入口均接受调用者提供的常量和无符号轮数。零轮在任何内存访问前返回。
常量与状态重叠时选择逐轮回写，保留下一轮读取已更新内存的行为。
正常调用仅在末轮后存储状态。64 字节栈帧保留 d8–d15；
x18 和被调用者保存 GPR 保持不动。载入和存储精确覆盖 120 或 240 字节状态。

`oracle.py` 从单项式独立构造五位布尔真值表，逐位代入，并应用循环 XOR 抽头和整数旋转。
它检查全部正常轮数、直至 37 的额外轮数、全部 16 种状态与常量对齐、
每种正常轮次拆分、字节重叠、零轮不可访问指针、常量不可变性和保护页。
公开 API 对照冻结参考模块比较部分输入输出位、rate 边界、多块消息、
任意输出长度和输入输出重叠。

`public_pages.py` 使用可复用的四参数 ABI 探针、只读输入、输出哨兵和保护边界
检查完整公开入口。完整冻结 KAT 覆盖三个注册参数各自的全部四族向量。

从仓库根目录运行的示例，使用新的缓存路径：

```bash
python3 -B tools/arm_optimization.py build --id hash-08 --jobs 14 \
  --work "$CACHE/work" --output "$CACHE/build"
clang -O2 -fPIC -march=armv8.4-a+crypto+sha3 -dynamiclib \
  vendor/ngcc-opt-aarch64/hash-08/asm/duet.S \
  vendor/ngcc-opt-aarch64/hash-08/tests/abi.S -o "$CACHE/kernel-abi.dylib"
python3 -B vendor/ngcc-opt-aarch64/hash-08/tests/oracle.py --release-tests \
  --kernel-library "$CACHE/kernel-abi.dylib" --baseline "$BASELINE" \
  --optimized "$CACHE/build/modules" --output "$CACHE/oracle.json"
clang -O2 -fPIC -dynamiclib \
  vendor/ngcc-opt-aarch64/hash-09/tests/abi.S -o "$CACHE/public-abi.dylib"
python3 -B vendor/ngcc-opt-aarch64/hash-08/tests/public_pages.py \
  --modules "$CACHE/build/modules" --abi "$CACHE/public-abi.dylib" \
  --output "$CACHE/public-pages.json"
python3 -B "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-08.build.json" \
  --output "$CACHE/full-kat"
```

原生发布版每参数通过 10,240 次独立原语比较、7,040 个常量/状态重叠用例、
71,424 个轮次拆分用例、17,280 次原语 ABI 探测、1,024 个原语保护页放置、
84,480 次公开 API 比较和 2,880 次公开 ABI/页检查。
全部十二族冻结 KAT 通过。源码摘要、构建收据、反汇编、保留的前驱模块
和原始计时样本位于仓库外战役缓存的 `round2-resume/hash-08` 下。

两次独占配对测量使用 56 字节消息、每样本 256 次调用和 30 样本 × 3 个交替批次，
归一化到单次调用。相对冻结参考，Duet-512 测得 1.765/1.736×，
Duet-768 测得 3.628/3.651×，Duet-1024 测得 3.636/3.646×。
较大参数在两次测量中均超过 3.5×；Duet-512 仍低于 2.5×。
相对保留的已发布前驱，直接配对收益为 1.491/1.786/1.800×。
在 4096 字节消息、每样本 32 次调用下，相对参考为 1.764/3.897/3.894×，
相对前驱为 1.527/1.826/1.834×。
唯一发布的比较表使用短消息确认结果。
