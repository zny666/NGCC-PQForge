# Scloud+ SME 小输出乘法尝试

192、512 参数的 AES、SHAKE、SM3 六组完整 KEM 均通过完整 API 与作者 KAT，
但均未通过完整流程平均值、中位数和 CPU 耗时采纳门槛，当前实现继续使用前序代码。
原语测试加速无法代表端到端收益，全部三方完整原始样本保留。

index.json 映射原始路径到 SHA256；objects/<SHA256>.gz 保存精确原文并按内容去重，
包括源码、五组原语边界及 sanitizer 检查、完整 KEM 数据、KAT 和构建输入。
