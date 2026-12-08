# QUBE 参考 KAT 绑定

[English](README-en.md)

全部五个参考参数集均使用官方 QUBE 归档发布的 `Implementations/Reference_Implementation/qube-*/KAT/` 向量，归档 SHA-256 为 `f5eedd8a4bf786cd5a56a21f2c7ad5cf3307939a1bf0aeca5041920067880396`。每份向量包含十条记录，并附有匹配的作者 `SHA256SUMS` 文件。参考参数集的 180 个 C/头文件与归档完全一致。

归档顶层 `Test_Vectors/` 提供了另一种实现配置的四份向量。绑定修复将先前的预期结果归档，并加入已发布的 192 参数集参考向量。

`tools/repair_qube_reference_vectors.py` 复现此绑定并记录向量与源码文件摘要。常数时间证据程序另通过 `make -C kem-33 exploit` 提供。
