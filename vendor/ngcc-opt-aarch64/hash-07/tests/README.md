# Dragon 第二轮源码交接

当前源码状态：仅静态分析与编辑，尚未构建、运行差分、KAT 或性能测量。
旧轮通过记录只适用于仓外 `original/` 快照，不适用于当前改动。

## 改动

- `asm/permutation.S` 保留全部 16 轮及原始 ARX 指令顺序，以宏内联到叶函数。
- `pqf_dragon_blocks` 在一次调用内完成多块吸收和容量区 feed-forward，
  25 个状态字保持 GPR 驻留，容量快照保存在 `d0-d7/d16-d24`。
- `pqf_dragon_squeeze` 直接输出多个完整 squeeze 块，块间保持寄存器驻留；
  仅在两个输出块之间做置换与 feed-forward。
- 共用 `glue/dragon_mode.h` 保留六参数官方 IV、容量、rate、输出长度语义。
  尾输入直接组字并加 `pd10*`，XOF 直接按字/字节输出，最后一字节清零无效位。
- 单个完整 squeeze 块走 C 直接输出，避免额外汇编状态装卸。

## 待验证

`verify.py` 保留原有 512 个置换及公共 API 差分用例，并增加：

- 三种容量的融合吸收、空消息 feed-forward、融合挤出独立差分；
  包括 0/1/2/3/17 块，非对齐地址、输出 canary 和最后状态检查。
- XOF 负长度、零长度、0 至 65 bit、字/块边界、多块加尾 bit；
  输入 rate 边界与重叠缓冲。

父 agent 需另跑官方完整 KAT、ABI 保持检查，以及重复哈希批次正式测量。
重点核对宏局部标签的 Apple assembler 语法、三组 lane 映射、
`r-1` bit 输入的额外零块、XOF 块间 feed-forward 次数和输出尾位。

## 指令

以下指令仅交接使用，本阶段没有执行。由父 agent 在当前测量结束后串行运行。
工作目录：`/Users/bytedance/dev/PQForge`。

```bash
python3 tools/arm_optimization.py build --id hash-07 \
  --work /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/build-work \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/build \
  --jobs 5

python3 vendor/ngcc-opt-aarch64/hash-07/tests/verify.py \
  --build-report /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/build/hash-07.build.json \
  --output /Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/differential
```

`--baseline-root` 可指定父 agent 的冻结参考模块根目录，目录下应有
`hash-07/lib/libDragon-*.so`；默认沿用原测试脚本的冻结参考目录。
`--output` 必须是尚不存在的差分目录，复测应另起新目录。

## 归档

`/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/hash-07/`：
`original/` 为未修改原版，`candidate-01/` 为内部轮函数调用版中间方案，
`candidate-02/` 为当前内联版，`HANDOFF.md` 包含静态成本分析和回退说明。

当前没有实测收益数据。短消息固定摘要仍主要受 ARX 置换成本限制；
2.5x/3.5x 是否达到，须以父 agent 的正式数据判定。
