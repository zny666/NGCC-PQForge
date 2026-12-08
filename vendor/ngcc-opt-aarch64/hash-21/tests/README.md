# Neulaser 验证

[English](README-en.md)

生产实现按摘要长度选择展开空轮、内联更新和有界归约路径。批处理入口将
unsigned count 的高 32 位清零；汇编要求 AdvSIMD 与 FEAT_SHA3。

三档已通过独立整数模型、全部 S-box 值、完整 uint64 归约、状态更新、
192 轮递推、部分位填充、公开 API、输入输出重叠、只读输入、保护页及
x18、x19–x29、d8–d15、SP 保存验证。全部四族冻结 KAT 已通过。

测试加载已经构建的模块，ABI 探针独立构建：

```sh
clang -arch arm64 -dynamiclib tests/abi-static.S -o /tmp/neulaser-abi.dylib
python3 tests/static_contract.py --released \
  --modules /absolute/path/to/modules \
  --reference /absolute/path/to/reference/modules \
  --abi-library /tmp/neulaser-abi.dylib \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-21/new-validation.json
```

标准测试参数为 56 B、每样本重复 256 次、30 个样本、3 批交替测量。
两场相对冻结参考的端到端倍率分别为：

| 摘要 | 正式测量 | 独立确认 |
| --- | ---: | ---: |
| 512 | 1.9654× | 1.9425× |
| 768 | 2.1634× | 2.1317× |
| 1024 | 2.0637× | 2.0876× |

确认场相对已发布 ARM 前驱为 1.2442×、1.4306×、1.6619×。
4096 B / 32 次重复测量相对前驱为 1.3208×、1.4660×、1.6803×。
三档均有实际收益，仍低于 2.5× 目标。最终对比表采用独立确认场。
