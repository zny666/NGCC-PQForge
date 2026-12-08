# CHash AArch64 汇编

[English](ASSEMBLY-en.md)

`CHash_512` 和 `CHash_1024` 均仅替换候选哈希翻译单元，
使用 `tools/arm_optimization.py` 接受的配置模式。
参考文件、冻结 NEON 文件和共享文件均保持不变。

`asm/permute.S` 在全部 28 轮中将 384 个展开的半字节保存在 24 个向量寄存器中。
S 盒使用寄存器 `TBL`；行混合使用向量 XOR；半行旋转使用 `EXT`。
字节展开和打包仅在置换边界发生。保存并恢复被调用者保存寄存器 v8-v15 的低半部分。

`hash_asm.c` 包含参数对应的参考文件，以复用常量、变体构造、填充和计数器序列化。
新哈希和 LDXOF 路径调用汇编置换。参考辅助函数导出仍可用，
参考 API 被重命名以用于诊断。

## 复现

在仓库根目录，将 `CACHE` 设置为仓库外的构建/证据目录：

```bash
export PYTHONDONTWRITEBYTECODE=1
CACHE=/Users/bytedance/Library/Caches/pqforge-arm-optimization/nibble-hashes
python3 tools/arm_optimization.py build --id hash-03 \
  --work "$CACHE/work/hash-03" --output "$CACHE/build" --jobs 4
python3 vendor/ngcc-opt-aarch64/hash-03/test_assembly.py \
  --baseline /Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules \
  --optimized "$CACHE/build/modules" --output "$CACHE/differential/hash-03.json"
```

差分驱动还通过本地测试入口服务另外两个负责的半字节哈希候选。
它覆盖全部参数、随机消息、全零/全一模式、部分字节、块边界、
输入不可变性、输出保护、有效空输入、错误码和 CHash LDXOF。

使用 `tools/benchmark_arm_optimization.py`，提供全部三份构建收据、
冻结基线、缓存的 `pqforge-ngcc` 运行器和 `ngcc_kat` 测试框架。
每次运行使用新输出目录。默认执行完整 KAT。
待其他计算任务结束并获准进行协调后的串行运行后，再使用 `--qualify`。
短消息单次调用计时存在量化效应；应查看原始墙钟和进程 CPU 样本，并包含多块消息长度。

证据位于仓库外的 `$CACHE` 下：`build/`、`differential/`、
`exploratory-paired/` 和 `exploratory-4096/`。
探索测得的加速比尚不属于正式性能验收。
