# Vedak-1024 AArch64 优化证据

完整 API 耗时：均值降低 39.919273%，中位数降低 40.888473%；CPU 均值降低 40.303279%，中位数降低 40.868975%。每侧 30×3，共90样本。

源码、完整输出、原始样本和编译选项已绑定；独立普通 O2 重建、整数模型、接口输出与导出符号检查通过。

[独立验收](parent-review.json) · [普通重建核验](parent/verified.json) · [完整接口与整数模型记录](parent/integer-api.json) · [原始样本](raw/) · [生成KAT](generated-kat/)

完整验证范围和限制见 parent-review.json 与 campaign/RESULT.md；二进制身份保留于原始缓存，源文件及测量文本随本目录保存。
