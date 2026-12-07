# 三平台性能总览

[完整 CSV](overview.csv) · [各平台数据入口](README.md)

CSV 按候选、参数、接口与操作对齐各平台参考均值和当前采用优化均值，耗时单位为 µs。speedup 为同平台参考均值除以优化均值；完整流程汇总 keygen、sign、verify 或对应类别的必要操作。缺少测量时留空。cycles 按[频率配置](overview-frequencies.json)估算。

具体改动相对此前采用实现的配对收益和验证范围见各算法 evidence。
