# MoFang 验证

[English](README-en.md)

寄存器循环调度移除轮函数体的栈访存。DBL 在调用者保存 GPR 中保留共享的第三套调度，
并保留其 P0 旋转语义。DM 和 DBL 使用 64 字节栈帧、八对显式偶/奇轮和 SHA3 EOR3/XAR。
向量 v31 在全部旋转中保持零。小端吸收快路径使用 memcpy；显式解码器仍作回退。

全部六个参数通过独立标量原语比较、完整哈希位长和边界差分、非对齐访问、
偏移重叠、输入/密钥不可变性、周边保护区及每参数九次 API/内核 ABI 探测。
每参数运行 768 次原语检查；固定哈希各运行 452 次 API 检查，
XOF 参数各运行 8,136 次 API 检查。每族冻结 KAT 均通过。

最终构建的两次独占 56 字节、256 次重复、30 样本 × 3 批次测量得到：
256 0.778/0.766×、512 0.827/0.827×、768 1.825/1.832×、
1024 1.778/1.770×、256-XOF 0.845/0.843× 和 768-XOF 1.528/1.522×。
DM 参数仍慢于冻结参考。已发布比较采用最终确认结果，归一化到单次哈希。
前驱、中间源码及其证据保留在战役缓存。

```bash
BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization
python3 vendor/ngcc-opt-aarch64/hash-19/tests/validate.py \
  --build "$BASE/round2-resume/hash-19/build02" \
  --output "$BASE/round2-resume/hash-19/new-validation" \
  --abi-probe "$BASE/round2-resume/sign-34/abi8.so"
python3 "$BASE/round2-resume/full-kat.py" \
  --build "$BASE/round2-resume/hash-19/build02/hash-19.build.json" \
  --output "$BASE/round2-resume/hash-19/new-full-kat"
```

从仓库根目录运行，使用新输出。差分 oracle 使用不可变模块和
`hash-batch-b/reference/hash-19` 中的标量包装。
ABI 探针支持八个转发参数，包括 DBL 的六个指针。
构建和测试完成后再进行性能测量。
