# Cuishen 验证

[English](README-en.md)

双路 OCTARX 保留全部 64 轮、八轮消息寄存器重命名和原输出存储顺序。
链状态与计数器驻留 SIMD 寄存器，XAR 融合旋转与 XOR，EOR3 合并轮密钥。
d8/d9 使用原 96 B 栈帧的空闲区保存。实现要求 AdvSIMD 和 FEAT_SHA3，
由构建器检查本机指令集支持。

最终密钥直接复制数值形式的链状态，再按原有部分位规则解析任意尾长度。
轮数、常量、双字计数器、feed-forward 和输入输出重叠语义由整数模型验证。

`oracle.py` 从 SHA-256 固定的参考源码读取 IV 与常量字面量，独立实现
64 轮递推和完整哈希。测试涵盖随机常量、随机计数器、非对齐地址、
输入/密钥/常量别名、逐字输出重叠、摘要 canary、公开 API 错误输入、
基础 AAPCS64 保存和 macOS 精确尾地址保护页。

先使用仓库构建器生成三档模块，再独立构建测试探针：

```sh
clang -arch arm64 -O2 -fPIC -march=armv8-a+simd \
  -dynamiclib tests/abi.S -o /tmp/cuishen-abi.dylib
python3 tests/oracle.py --parameter 512 \
  --module /absolute/path/to/libCuishen-512.so \
  --module-sha256 MODULE_SHA256 \
  --reference /absolute/path/to/CryptHash_Cuishen-512.c \
  --reference-sha256 REFERENCE_SHA256 \
  --witness /tmp/cuishen-abi.dylib \
  --output /absolute/path/to/new-oracle-512.json
```

768 和 1024 档使用各自模块与冻结参考源码。`verify.py` 另行比较冻结模块、
原 C 内核和公开 API。发布前使用全部四族冻结 KAT（包含长消息和 loop），
核对最终模块指令集；正式与确认测量均使用 56 B、256 次重复、30×3 样本，
另测直接前驱和 4096 B / 32 次重复的长消息。

三档全部通过独立整数模型、差分、ABI、保护页和 12 份完整冻结 KAT。
两次短消息测量相对冻结参考为 2.19–2.26×，相对上一版为 1.47–1.56×；
4096 B 长消息相对冻结参考为 2.34–2.39×，相对上一版为 1.46–1.57×。
各档均有增益，目前尚未达到 2.5×。
