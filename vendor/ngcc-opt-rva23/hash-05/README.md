# hash-05 uHash — RVA23（K3 实测）整轮 nibble SPN 向量化

[English](README-en.md)

后端身份 `RVA23_Assembly`。uHash 为 32 字节状态（X[16]‖Y[16]）52 轮 nibble SPN 分组密码构成的海绵哈希；三参数（512/768/1024）共用同一 RoundFunction/KeySchedule，仅分支数 A 与 IV 不同，故单一胶水覆盖全部参数。

## 内核（asm/gen_uhash.py → asm/uhash.S，e8 m1）
32 字节状态恰合 VLEN=256 单 m1 向量。
- `pqf_uhash_round(P,C,RK)`：PK=P^RK（32 字节 vxor）；S 盒为 nibble-wise（高低 nibble 各经同一 4 位置换 P4），16 项 vrgather 替代 256 项查表；拆分 X/Y（vslidedown 16）；线性层 ROL32_4/8/20 = 4 字节组内 vrgather（IDX8/IDX16/IDX3）+ nibble 移位 + vxor；NibblePermuitation(X,PL)/(Y,PR) 用 hi‖lo 展开（vslideup 16）+ 两条复合索引 IE/IO vrgather 一次完成 32-nibble 置换打包；C=CL‖CR。
- `pqf_uhash_nibperm_f/g(x,y)`：KeySchedule 所用 F/G 置换，同复合索引法。

## 胶水（uhash_rvv.c）
RoundFunction → 汇编整轮；NibblePermuitation 按 P==F/G 分派汇编。**消除定长堆分配**：BlockCipher 轮密钥改栈数组（参考每次 malloc/free 54 块），顶层 18 个定长缓冲改栈数组（仅变长消息 M 保留 malloc）；利用整轮先载 P 后存 C 的别名安全性改原地迭代，省去每轮回拷。此项将加速由 ~2.7× 提至 ~4.7–4.9×。

## K3 注意
vsetivli 立即数 ≤31（vl=32 用 li+vsetvli）；vrgather 表索引可达 VLMAX−1，hi‖lo 展开须 32 lane 有效。

## 验证
3 参数 × 300 次差分（含非字节对齐位长、随机消息、越界守卫）900 次逐位一致；完整 KAT + 30×3 确认 4.69×/4.79×/4.94×（target）。
