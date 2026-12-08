# Eijen 验证

[English](README-en.md)

融合置换在全部五个参数模块上通过：

- 每模块 195 个独立任意状态/轮常数用例，包括非对齐缓冲和保护区。
- 每模块 2,363 个公开 API 差分用例，包括部分位、rate 边界、
  输入输出重叠、流式处理和参数处理。
- 每模块 AAPCS64 保持及全部四族冻结 KAT。

两次串行配对运行采用 30 样本 × 3 批次，每样本 256 次哈希，
耗时归一化到单次哈希。最终运行测得的端到端基线/优化比值：

| 参数 | 加速比 |
| --- | ---: |
| Eijen-256 | 1.078225× |
| Eijen-384 | 1.079364× |
| Eijen-512 | 1.073094× |
| Eijen-768 | 1.071195× |
| Eijen-1024 | 1.074917× |

这些收益较小，低于战役的 2.5× 门槛。前一次运行五个参数测得 1.069–1.087×。

运行 `kernel_round2.py --optimized MODULE_ROOT --output RECEIPT.json`，
随后运行 `validate.py --id hash-09 --baseline BASELINE_ROOT --optimized MODULE_ROOT
--harness KAT_HARNESS --output FRESH_CACHE_DIRECTORY --workers 5`。
完整原始构建、正确性和配对计时证据保留在战役缓存的 `round2-resume/hash-09/` 下。
