# BRA 域与协议验证

[English](README-en.md)

PMULL 内核替换次数 67、83 和 127 的域乘法与平方。
归约、求逆迭代顺序、采样器和协议编码保留提交版本行为。
次数 67/83 的未归约乘积占三个字，次数 127 占四个字。
三字内核在声明范围内写入。

三个参数均通过独立域模型、确定性 PK/SK/CT/SS 字节比较、种子重置、
损坏和短密文检查、输出保护及完整提交 KAT。

正式串行测量使用三个配对批次，每批 10 个样本。
BRA-128、BRA-256 和 BRA-512 相对冻结参考的端到端中位数加速比
分别为 12.4398x、15.8583x 和 23.6866x。

使用 `tools/arm_optimization.py build --id kem-06` 构建。
使用其构建报告中的模块路径：

```sh
python3 vendor/ngcc-opt-aarch64/kem-06/tests/field_differential.py \
  /absolute/libBRA-128.so --field 67
python3 vendor/ngcc-opt-aarch64/kem-06/tests/field_differential.py \
  /absolute/libBRA-256.so --field 83
python3 vendor/ngcc-opt-aarch64/kem-06/tests/field_differential.py \
  /absolute/libBRA-512.so --field 127
python3 vendor/ngcc-opt-aarch64/kem-06/tests/protocol.py \
  --baseline /absolute/frozen/modules --optimized /absolute/build/modules \
  --output /absolute/new/protocol-evidence
```

域模型包含非规范高位和参考求逆特有的输出输入别名行为。
协议比较在隔离子进程中运行各模块，并保存完整字节记录。
