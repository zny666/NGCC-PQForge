# Mozi 验证

[English](README-en.md)

寄存器路由 AdvSIMD 内核保留全部 256 字节状态。
其 S 盒链交错执行，MDS 平面旋转使用操作数路由，
ShiftRow 通过 EXT/SLI/SRI 旋转完整 128 位字。ISA 要求仍为 AdvSIMD。

`model.py` 在独立 128 位整数平面上求值 GF(16) MDS 矩阵。
它不解释汇编，也不从优化内核派生期望输出。
每模块执行 13,042 次检查：全部轮数 0–24 和偏移 0–15、
随机全宽常量、全零/全一状态及前四个阶段中的全部单比特输入。
`validate.py` 还运行保留的标量/公开差分、34 次 ABI 检查、
50 个保护页放置、部分位 XOF 宽度与挤出边界、
输入不可变性及完全/部分输出重叠。十个生产模块均通过这些门禁。

示例，使用仓库外的新路径：

```bash
python3 tools/arm_optimization.py build --id hash-20 \
  --work "$CACHE/work" --output "$CACHE/build" --jobs 14
clang -dynamiclib -O2 -fPIC "$ABI_SOURCE" -o "$CACHE/abi.so"
python3 vendor/ngcc-opt-aarch64/hash-20/tests/validate.py \
  --build "$CACHE/build" --output "$CACHE/validation" --abi "$CACHE/abi.so"
python3 "$FULL_KAT_DRIVER" --build "$CACHE/build/hash-20.build.json" \
  --output "$CACHE/full-kat"
```

现有差分从 `hash-batch-b/reference/hash-20` 缓存导入不可变标量 oracle；
ABI 源码为战役的八参数 `round2-resume/abi8.S`。
完整冻结 KAT 是额外发布门禁，覆盖十个模块全部注册 KAT 族。
Apple 原生库和 AArch64 ELF 目标均成功汇编。
单独的前驱检查保留负轮数行为、空常量零轮及不可变状态/常量别名。

两次独占配对运行使用 30 样本 × 3 批次、56 字节消息及每样本 256 次调用，
归一化到单次调用。确认运行相对冻结参考为 2.508–2.833×。
MOZI-384-XOF-1024 初次为 2.489×，确认时为 2.508×，
因此其 2.5× 分类接近门槛。
相对保留的已发布前驱，56 字节直接配对测得 1.155–1.210×。
在 4096 字节、每样本 32 次调用下，相对参考为 2.756–2.873×，
相对前驱直接收益为 1.190–1.212×。

唯一发布的比较表采用 56 字节确认数据。
两次运行、长消息测量、前驱原始样本、源码/构建固定记录、
全部冻结 KAT 及负值/空值/别名收据保留在仓库外战役缓存的
`round2-resume/hash-20/static-register-r2-Lb3V33q1/released-01` 下。
