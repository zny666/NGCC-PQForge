# QingLuan 算术、哈希和协议验证

[English](README-en.md)

四行 NEON 点积加速校验子矩阵乘法。
流式多流水 SM3 和上下文本地四计数器 XOF 保留提交版本的前缀、填充和字节序列。
全部翻译单元通过清单的强制包含使用 `glue/pqf_qing_hash.h`；
实例化这些私有上下文的外部测试必须使用匹配布局。

四个参数均通过哈希/XOF 与算术差分、矩阵重叠与尾检查、采样器和轮扩展比较、
完整提交 KAT、确定性 PK/SK/签名字节比较、种子重置、
签名/消息拒绝检查和 ABI 探测。
XOF 输出还在计数器 255、65535 和 uint32 回绕处匹配独立 SM3 计数器构造。

正式串行测量使用三个配对批次，每批 10 样本。
128、256、384 和 512 等级相对冻结参考的端到端中位数加速比
为 1.5630x、1.9513x、2.2931x 和 3.0132x。

使用 `tools/arm_optimization.py build --id sign-20` 构建。
使用构建报告中的模块路径为每个等级运行差分测试：

```sh
python3 vendor/ngcc-opt-aarch64/sign-20/tests/differential.py \
  --level 128 --baseline /absolute/libQingLuan-128.reference.so \
  --optimized /absolute/libQingLuan-128.optimized.so
clang -dynamiclib vendor/ngcc-opt-aarch64/hash-21/tests/abi.S \
  -o /absolute/hash-abi.dylib
python3 vendor/ngcc-opt-aarch64/sign-20/tests/boundaries.py \
  --baseline /absolute/frozen/modules --optimized /absolute/build/modules \
  --abi-probe /absolute/hash-abi.dylib --output /absolute/new/boundary-evidence
```

边界测试检查全部等级的输出哨兵和完整签名。
每次调用使用各自的缓存和记录目录；全部构建和正确性测试完成后再测量性能。
