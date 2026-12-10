# Cuishen（hash-06）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-06/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

热点为 OCTARX 分组密码：`key_schedule`（64 轮，维护 m[16]/b[LINK_WORDS]/cnt[2]，每轮 3 次 memcpy）与 `octarx_encrypt`（64 轮 `round_function`，每轮一次状态 memcpy）。`compress_one_block` 与 `finalization` 各调用 **两次** `octarx_encrypt`（top/bottom 两条独立路径，输入仅差第 3 字的第 0 位）。

- **核心浪费**：两次 `octarx_encrypt` 传入**完全相同的 master_key 与 counter**，因此 `key_schedule` 被重复计算一遍，产出完全相同的 256/512 字轮密钥数组。
- **采用改动**：新增 `octarx_encrypt_rk(in, round_keys, out)`（跳过密钥扩展）与 `octarx_pair(in0, in1, key, counter, out0, out1)`（**只扩展一次**，再驱动两条路径）。`compress_one_block` 与 `finalization` 的两处调用各替换为一次 `octarx_pair`。两条路径的前馈异或顺序不变。
- 密码循环**保持参考的数组形式**（`state`/`next` + memcpy），因为 gcc 15.2 对该形式的寄存器提升很好。

`key_schedule`、`round_function`、`lsb_separate`、填充与哈希 API **逐字保留**。

汇编入口：[asm/cuishen.S](../../../../vendor/ngcc-opt-rva23/hash-06/asm/cuishen.S) 为占位 leaf（本次收益来自 C 层共享密钥调度，尚未落地寄存器驻留 OCTARX 内核）。配置声明的 ISA 要求：`zbb`。

## 两条被否定的路线（实测）

1. **把 key_schedule 的 m/b/cnt 改成指针双缓冲、以指针交换替代每轮 3 次 memcpy**：实测 **0.856× / 0.897× / 0.914×（负收益）**。原因是参考的数组形式让 gcc 能把状态提升到寄存器，指针化引入别名后反而落回内存。已回退，`key_schedule` 保持原样。
2. **更早一轮：对单条串行 ARX 链做 RVV 向量化 + 状态重排**：实测 **0.41×**，已废弃。aarch64 的 3.91× 走的是不同方向——向量化**两个独立 cipher 实例**（top/bottom 配对进 2 lane），把所有重排交给标量寄存器重命名，并现算轮密钥、不建 round_keys 数组。

## 为什么只有 1.3× 而不是 aarch64 的 3.9×

K3 上 gcc 15.2 对参考的编译质量已经很高：实测共享后每轮约 26 cycles，接近该核标量峰值 IPC。共享密钥调度只消除了重复的那一半扩展，剩余成本以两条密码路径为主，因此端到端为 1.26–1.34×。

融合式寄存器驻留内核**已实现并实测，无收益，已回退**：m[16]+b[4]+cnt[2] 常驻 GPR、两实例配对进 4 个 e64 vl=2 向量、8 轮宏块吸收全部重排（m 旋转 6 周期 8、b 移位周期 4、cnt 与密码状态周期 2）、现算轮密钥、无 round_keys 数组、无每轮 memcpy。200 组随机配对块 × 64 轮的独立 oracle 逐位一致，KAT 通过，但端到端 **1.255×**，略低于共享密钥调度的 C 版（1.282×）。

原因：asm 与 gcc 都停在约 **27 cycles/轮**——串行 ARX 与密钥调度的依赖链把 IPC 压到同一水平，消除访存并不能突破它。此前"估算约 3×"是按理想 IPC 推的，实测证伪。**Cuishen-512 已无剩余优化点**；768/1024 的 LINK_WORDS=8 需 26 个密钥寄存器，连该设计都放不下。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| Cuishen-512 | [glue/CryptHash_Cuishen-512.c](../../../../vendor/ngcc-opt-rva23/hash-06/glue/CryptHash_Cuishen-512.c) |
| Cuishen-768 | [glue/CryptHash_Cuishen-768.c](../../../../vendor/ngcc-opt-rva23/hash-06/glue/CryptHash_Cuishen-768.c) |
| Cuishen-1024 | [glue/CryptHash_Cuishen-1024.c](../../../../vendor/ngcc-opt-rva23/hash-06/glue/CryptHash_Cuishen-1024.c) |

替换由 `tests/make_overlays.py` 从参考源码生成。512 为 4 字链接值、768/1024 为 8 字，旋转常量也不同，故按参数分别生成；`octarx_pair` 用 `LINK_WORDS` 表达，三参数共用同一模板。

## 验证

- 完整 KAT 通过（3 参数）。
- 差分（`tests/rva23/hash-06/differential.c`）：3 参数 × 120 个消息位长 = 360 次逐位一致，含空输入、非字节对齐位长、rate 边界（rate−2/rate−1/rate/rate+1）、双块边界与多块消息；另检查末字节未用低位注入 junk 后摘要不变。差分在空闲 cpu3 上执行，不干扰 cpu2 的计时。
- 配对测量含逐样本正确性与确定性公开输出校验。
- 指针双缓冲版本曾 KAT 通过但性能为负，已回退；当前采用版本 KAT 通过。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | N |
| --- | ---: | --- | ---: |
| Cuishen-512 | 1.282× | below_target | 90 |
| Cuishen-768 | 1.256× | below_target | 90 |
| Cuishen-1024 | 1.337× | below_target | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替。**诚实记为 below_target**：为真实正收益且 KAT 通过，但未达 2.5× 门槛。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。
