# LLH 验证

[English](README-en.md)

交付的 32/64 位标量内核在 GPR 中保存 24 个字，并复用六个非线性输出。
它们保留 x19-x30，避开 x18，使用 128 字节栈帧保存寄存器和循环控制。
96/128 位内核保留 24 个向量字，使用不重叠寄存器族的奇偶分配，移除栈上 T。
特性清单声明 SHA3 EOR3/XAR。三次查表置换实现 96 位旋转，并排除结构体填充 lane。

全部四个参数通过 API 位长/边界/对齐差分、每参数 192 次标量原语比较、
每参数 1,344 次含任意常量和轮数的独立整数模型检查，
以及每参数九次 API/内核 ABI 探测。每族冻结 KAT 均通过。

最终构建的两次独占 56 字节、256 次重复、30 样本 × 3 批次测量相对冻结参考得到：
LLH-256 0.806/0.811×、LLH-512 0.714/0.702×、
LLH-768 1.215/1.193× 和 LLH-1024 1.483/1.468×。
小参数仍慢于参考。其交付实现相对前驱有改进；
测量以及失败或中间候选保留在仓库外战役缓存。
已发布比较采用最终确认结果，归一化到单次哈希。

在仓库根目录使用成功构建和战役的四参数 ABI 探针复现差分/模型/ABI 门禁：

```bash
BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization
python3 vendor/ngcc-opt-aarch64/hash-16/tests/validate.py \
  --build "$BASE/round2-resume/hash-16/build04" \
  --output "$BASE/round2-resume/hash-16/new-validation" \
  --abi-probe "$BASE/round2-resume/hash-09/validation02/abi.so"
python3 "$BASE/round2-resume/full-kat.py" \
  --build "$BASE/round2-resume/hash-16/build04/hash-16.build.json" \
  --output "$BASE/round2-resume/hash-16/new-full-kat"
```

差分 oracle 使用不可变参考模块及 `hash-batch-b/reference/hash-16` 下的独立标量包装。
输出路径必须是新路径。全部构建和测试完成后再进行性能测量。
