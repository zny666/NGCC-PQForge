# 第二轮验证通过

[English](README-en.md)

本目录仅属于当前候选。`generate.py` 只生成或比较源码文本，默认只写同候选
`asm/permutation.S`，不依赖或修改 `hash-09/tests/generate.py`。
`validate.py` 和 `parent_validate.sh` 会构建并运行，须由父进程统一执行。
父进程已完成原生构建和验证：32 项布尔真值、5580 次置换模型调用、
12644 项具名 hash/XOF 差分，正式模块 API/ABI 与16份完整冻结 KAT 全部通过。
独占 256rep 30×3 端到端为 1.788542× / 1.796667× / 1.794479× / 1.819064×
（512 / 768 / 1024 / XOF），低于2.5×目标。

## 改动与风险

- 保留 `pqf_f1600(void *)`、200 字节原地状态、16 轮及全部常量。
- 非线性列输入为 `a,b,c,d,e`，共享 `t=d&e`、`q=c&d`：
  `u=b^(a&(q^e))^(t&~c)`，`v=c^(b&(t^a))`，
  `w=d^(b&c)`，`x=e^q`，`y=a^t`。
- 每列由 16 条逻辑指令加 5 条 `mov` 降至 13 条；输出寄存器直接成为
  下一层逻辑状态，pi 仍只重命名，最终按映射存回。
- theta 保留原公式和指令数，将五个独立 `ROR(P,k)` 排在五个 `eor3` 前；
  最后一个旋转覆盖已死亡的 P，仍只用六个临时寄存器，v31 专作零。
- d8-d15 低 64 位及 64 字节栈帧保持原保存/恢复方式；无新增状态访存。
- C glue、浮点、算法 RNG、bit padding、公开 API、overlap 语义均未改。
- 主要风险：跨轮映射及最后一个 P 的覆盖时机需原生差分确认；
  新的逻辑指令混合与旋转批排可能受目标 CPU 吞吐、物理寄存器和调度限制。
  640 条源码指令减少不是端到端性能证明，也不表示达到 2.5×/3.5×。

## 静态复现

以下在仓库根目录执行，将 `ID` 设为 `hash-14` 或 `hash-15`：

```bash
ID=hash-14
python3 vendor/ngcc-opt-aarch64/$ID/tests/generate.py --check
python3 vendor/ngcc-opt-aarch64/$ID/tests/generate.py --serial-theta \
  --output "$BASE/candidates/boolean-rename-serial-theta.S"
```

`--serial-theta` 为对照候选，只改变 theta 排列；尚无失败或性能判定。
不得通过旧 hash-09 生成器重新覆盖本轮汇编。

## 父进程验证

原 overlay 在 `$BASE/original/hash-14` 和 `$BASE/original/hash-15`。
先暂停其它构建/测试/计时，确认 FEAT_SHA3，统一分配测试时段。

```bash
export BASE=/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/laurus-litchi
ID=hash-14
python3 vendor/ngcc-opt-aarch64/$ID/tests/validate.py \
  --allow-build-and-run --frozen "$BASE/original/$ID" \
  --work-dir "$BASE/parent-differential-$ID"
```

分别对两候选执行。低层用独立、展开的参考 ANF 标量模型比较真实原生汇编，
不导入生成器表达式；包含 32 项布尔真值、零/全一/交替值、1600 个 walking-bit、
256 个确定性摘要填充值，每项连续三次 permutation，并检查前后状态哨兵。
`abi.S` 原生探针检查 d8-d15 保持及置换结果。
高层与冻结 overlay 比较八个参数的所有输出字节及缓冲区外字节：
0..64 bit、吸收/末块边界及 ±1/7/8/63/64 bit、8192/32768 bit 输入，
XOF 非整字节输出、多次 squeeze，以及不重叠、完全重叠、两向偏移一字节重叠。
长度参数按实现的 bit 语义传递，不按个别原注释的 byte 描述修改。
此差分覆盖不能替代官方全 KAT。

已准备完整父进程入口，`BASELINE`、`RUNNER`、`HARNESS` 必须指向父持有的、
已核验的同平台参考模块包、原生计时器、KAT harness；`RUN` 必须为新的仓外目录：

```bash
export BASELINE=/absolute/path/to/reference-modules
export RUNNER=/absolute/path/to/native-benchmark-runner
export HARNESS=/absolute/path/to/ngcc_kat
export RUN="$BASE/parent-validation"
bash vendor/ngcc-opt-aarch64/hash-14/tests/parent_validate.sh --allow-build-kat-timing
```

该入口串行完成两候选原生差分、统一工具构建、八参数 full KAT 和正式
`--hash-repetitions 256 --samples 30 --batches 3 --workers 1 --qualify`。
默认真实端到端消息为 56 bytes，与父正式口径一致时采用；其它消息长度另起证据目录。
统一资格过滤器若跳过任何参数，覆盖检查会失败，不能宣称全八项通过。
父须补齐被跳过参数的独立全 KAT，并按已有受限政策决定其计时资格。

只将全 KAT/差分通过且真实端到端加速比 >1 的参数交父归档，记录 2.5×/3.5×
目标是否达到。旧的短 hash 粗粒度数据不能代替本轮测量。
对照方案、日志、源码快照、原始样本均留缓存；正式数据更新到主对比表。
`validate.py` 的独立探针编译使用 O3，统一 E2E 构建沿用仓库 O2；
探针只判断正确性，禁止用其吞吐推断正式收益。
