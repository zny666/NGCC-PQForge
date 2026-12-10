# Mozi（hash-20）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/hash-20/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

参考 `permutation` 把 256 字节状态位切片成 **A/B/C/D 四个数组共 1 KB 栈空间**，每轮 `memcpy(C,B,256)` 与 `memcpy(A,D,256)`，装载/回写各用 256 次逐字节移位或，S 盒/MDS/ShiftRow 全部走数组下标。gcc -O2 下几乎每个字都落在栈上，实测 **约 537 周期/轮**。

本轮把整轮改成**对 32 个具名 64 位局部变量的原地直线代码**（[glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c)，由 [glue/gen_mozi.py](../../../../vendor/ngcc-opt-rva23/hash-20/glue/gen_mozi.py) 生成）：

- **S 盒**：每个 (y,half) 组只用 2 个临时量，4 个输出直接写回 4 个输入寄存器（每个输入的最后一次使用先于其被覆盖）。
- **MUL**：参考的 `MUL(x0,x1,x2,x3)` 是四个固定槽位之间的值旋转加一次反馈异或；用具名变量表达后 gcc 直接做寄存器重命名，**零 mov**。
- **MDS**：全部为原地异或，`memcpy(C,B)` 消失。
- **ShiftRow**：每个 128 位单元原地旋转（2 个临时量），`memcpy(A,D)` 消失；按轮展开后 `rhoY[r mod 4]` 与 `RCON[r]` 全部是编译期常量。
- **装载/回写**：参考的逐字节循环其实就是普通小端 64 位装载/存储，改为每字一次 8 字节 `memcpy`。

实测 **约 83 周期/轮**，置换本身 **6.4–6.5×**（20 轮与 24 轮各自 300 例差分逐字节一致）。

**sponge 外层**（[glue/gen_wrappers.py](../../../../vendor/ngcc-opt-rva23/hash-20/glue/gen_wrappers.py) 生成 6 份实例胶水）：参考为整条消息 malloc 一份补零副本再 memset/memcpy，吸收循环逐字节异或。注意到参考的分组数对任意输入长度都恰为 `floor(full_bytes/rate) + 1`，因此**整块输入可原地吸收，只需在栈上构造一个尾块**，malloc/memset/memcpy 全部消失，逐字节异或改为 8 字节异或，`IV` 的 memset+memcpy 合并为一次 memset。

MOZI-768/1024 走 **F-sponge**：末块域分隔 `state[rate] ^= 0x80` 与每次置换前后的容量前馈。该结构逐字保留，只改填充/吸收机制；XOF 与两种普通 squeeze 均未改动。外层优化使单次置换实例再提升约 1.15×（如 MOZI-384 4.688×→5.367×），三次置换的 XOF-2048 提升较小。

**为什么不用 RVV**：S 盒按"固定 y、跨 4 个 plane"分组，MDS 按"固定 plane、跨 4 个 y"分组——同一批 32 个字被两种互相转置的方式分组，任何 lane 指派都会让其中一种变成跨 lane；而本板 `vrgather` 代价随 LMUL 增长（m4 约 43 周期、m8 约 146 周期），跨 lane 路线不可行。标量寄存器分配是此结构的可行解。

汇编入口：[asm/mozi.S](../../../../vendor/ngcc-opt-rva23/hash-20/asm/mozi.S)（标记函数；优化内核为上述直线 C）。配置声明的 ISA 要求：`v`。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| MOZI-1024 | [glue/CryptHash_MOZI-1024.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/CryptHash_MOZI-1024.c) + [glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c) |
| MOZI-384 | [glue/CryptHash_MOZI-384.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/CryptHash_MOZI-384.c) + [glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c) |
| MOZI-384-XOF-1024<br>MOZI-384-XOF-2048<br>MOZI-384-XOF-256 | [glue/CryptHash_MOZI-384-XOF.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/CryptHash_MOZI-384-XOF.c) + [glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c) |
| MOZI-512 | [glue/CryptHash_MOZI-512.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/CryptHash_MOZI-512.c) + [glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c) |
| MOZI-512-XOF-1024<br>MOZI-512-XOF-2048<br>MOZI-512-XOF-256 | [glue/CryptHash_MOZI-512-XOF.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/CryptHash_MOZI-512-XOF.c) + [glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c) |
| MOZI-768 | [glue/CryptHash_MOZI-768.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/CryptHash_MOZI-768.c) + [glue/mozi_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/glue/mozi_perm.c) |

## 验证

- [tests/verify_perm.c](../../../../vendor/ngcc-opt-rva23/hash-20/tests/verify_perm.c) + [tests/run_verify.sh](../../../../vendor/ngcc-opt-rva23/hash-20/tests/run_verify.sh)：板上对参考 `permutation` 做 300 例随机 256 字节状态差分，20 轮与 24 轮均 `ALL OK`，并给出逐轮周期数微基准。
- [tests/verify_api.c](../../../../vendor/ngcc-opt-rva23/hash-20/tests/verify_api.c) + [tests/run_verify_api.sh](../../../../vendor/ngcc-opt-rva23/hash-20/tests/run_verify_api.sh)：**整 API** 差分，6 个源变体各 597 例（每个部分字节偏移、6 个 rate 边界、300 个随机长度、8 种 XOF 输出长度），全部 `ALL OK`。
- 完整作者 KAT：10/10 参数 `pass`；配对 `--qualify` 含逐样本正确性与确定性公开输出校验。
- `permutation(unsigned char*, int)` 的导出签名与语义保持不变（按 roundNum 分派到 20/24 轮内核），`hash_sponge`、`CryptHash` 与全部填充逻辑逐字保留。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs。

| 参数 | 端到端均值提升 | 状态 | KAT | N |
| --- | ---: | --- | --- | ---: |
| MOZI-1024 | 5.266× | target | pass | 90 |
| MOZI-384 | 5.367× | target | pass | 90 |
| MOZI-384-XOF-1024 | 4.062× | target | pass | 90 |
| MOZI-384-XOF-2048 | 4.391× | target | pass | 90 |
| MOZI-384-XOF-256 | 4.692× | target | pass | 90 |
| MOZI-512 | 5.458× | target | pass | 90 |
| MOZI-512-XOF-1024 | 4.088× | target | pass | 90 |
| MOZI-512-XOF-2048 | 4.289× | target | pass | 90 |
| MOZI-512-XOF-256 | 4.761× | target | pass | 90 |
| MOZI-768 | 5.442× | target | pass | 90 |

确认运行 `--qualify --samples 30 --batches 3 --workers 1 --cpu 2 --hash-repetitions 64`，AB/BA 交替，每侧 90 个样本，56 字节消息。10/10 参数达 `target`（≥3.5×）。XOF-2048 需三次置换，故倍数略低于单次置换的实例。

验证口径与测量条件见[性能入口说明](../../README.md)。本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。