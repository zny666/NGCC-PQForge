# GreatWall（sign-13）RVA23 优化说明

[English](README-en.md)

本目录说明当前 RVA23 采用实现。参数与源码接入由 [implementation.json](../../../../vendor/ngcc-opt-rva23/sign-13/implementation.json) 定义；单线程性能在 SpacemiT K3（RVA23U64 子集，VLEN=256）上采集。

## 优化方法

上一轮只硬件化了 AES 单块加密，剖面显示瓶颈并不在 AES。本轮按 perf 逐层打开：

- **进位-less 乘法硬件化（zbc）**：`block_impl.h` 的 `REF_CLMUL64` 是**逐比特 64 轮**移位/掩码/异或。`clmul_block_clmul_ll/lh/hl/hh` 是它唯一的使用者，`poly128_mul` 调 3 次、`poly512_mul` 调 9 次，而 `qs_gf137_mul_constraint` 每约束发起 137×137 次 `quicksilver_mul`。改为 `clmul`/`clmulh` 两条指令后，该函数在 GreatWall128f 剖面中从 **53.70% 降到 3.56%**。
- **有限域乘法与归约硬件化**：`ref_gf_mul` 原本是比特串行教科书乘 + 比特串行归约，覆盖 GF(2^128/137/197/263/521)。改为 clmul 教科书乘 + **两次字级折叠**：五个域的抽头都满足 `2*max(taps) < degree`（128:7、137:21、197:21、263:93、521:32），所以第二次折叠后高位必然清零。差分验证 **125000 例全匹配**（5 个域 × 20000 随机乘 + 5000 平方）。
- **AES 密钥扩展硬件化（zvkned）**：`rijndael_key_expand` 在打开前两层后占 **30.46%**。`SECURITY_PARAM==128` 时 nb=4/nk=4/nr=10 恰好是标准 AES-128，用 `vaeskf1.vi` 一条指令出一个轮密钥（[asm/aes_keyexpand.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes_keyexpand.S)），**200/200 随机密钥与软件展开逐字节匹配**。192/256 的 Rijndael（nb=6/8）不适用 zvkned，改为字级 `sub_word` + 32 位异或；IV 计数器加法从逐字节改为大端字级。
- **QuickSilver 单比特特化**：四个 `qs_gfN_mul_constraint` 循环里两个操作数都来自 `quicksilver_combine_1_bit`，`.value` 只能是域元素 0 或 1。参考对每对比特做**两次**域乘；在 GF(2) 上展开 `(x.value+x.mac)(y.value+y.mac) = x.mac*y.mac + x.value*y.mac + y.value*x.mac + x.value*y.value`，后三项是条件异或，而 `mac0` 已经是 `x.mac*y.mac`，故**每对只需一次域乘**。比特直接取自 `x->bit[i].value`/`y->bit[j].value`，正是 `combine_1_bit` 消费的那个值，因此对任意输入逐位等价；verifier 路径不读 `.value`，保持原样。恒等式差分验证 **320000 例全匹配**（4 个安全级 × 20000 × 4 种比特组合）。
- **SM3 硬件化**：接入共享内核 [_shared/sm3/hw_compress.S](../../../../vendor/ngcc-opt-rva23/_shared/sm3/hw_compress.S)（K3 可执行的 draft `vsm3c`/`vsm3me` 编码），替换 `auxfunc.c` 与 `drng.c` 中的软件 `sm3_bit_compress`。

aarch64 用 FEAT_AES+FEAT_PMULL+FEAT_SHA3；K3 以 zbc/zvkned/zvksh 落地同一组热点。

### 头文件不可替换时的接入机制

`block.h`/`block_impl.h` 是头文件，不在可替换的 `.c` 源清单里，且 `-Isrc/<label>` 排在 overlay 包含目录之前；宏覆盖也够不到头文件内部**已经展开**的调用点（`block137_pow_bin`、`block137_mersenne_inverse*` 都在 `block_impl.h` 内部）。因此 [gen_block13.py](../../../../vendor/ngcc-opt-rva23/sign-13/gen_block13.py) 从钉住的参考逐字复制这两个头文件，只做三处改动：守卫改名、`REF_CLMUL64`、`ref_gf_mul`。diff 已确认其余内容一字未动。八个参数的 `block.h`/`block_impl.h`/`owf_proof.c`/`auxfunc.c`/`drng.c` 均逐字节相同，一对生成头文件 + 一份拼接覆盖全部参数。

`block_impl.c` 故意不包裹：它的 `extern inline` 实例化必须继续匹配参考定义。未包裹的翻译单元走参考外部定义，包裹的走硬件内联定义，两者结果相同。

## 参数与接入源码

| 参数 | 接入源码 |
| --- | --- |
| GreatWall128f<br>GreatWall128s<br>GreatWall192f<br>GreatWall192s<br>GreatWall256f<br>GreatWall256s<br>GreatWall512f<br>GreatWall512s | [clmul_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-13/clmul_rvv.h) · [block_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-13/block_rvv.h) · [block_impl_rvv.h](../../../../vendor/ngcc-opt-rva23/sign-13/block_impl_rvv.h) · [owf_proof_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/owf_proof_rvv.c) · [aes_impl_rvv.c](../../../../vendor/ngcc-opt-rva23/sign-13/aes_impl_rvv.c) · [glue/auxfunc.c](../../../../vendor/ngcc-opt-rva23/sign-13/glue/auxfunc.c) · [glue/drng.c](../../../../vendor/ngcc-opt-rva23/sign-13/glue/drng.c) |

生成器：[gen_block13.py](../../../../vendor/ngcc-opt-rva23/sign-13/gen_block13.py)（两个头文件）、[gen_owf13.py](../../../../vendor/ngcc-opt-rva23/sign-13/gen_owf13.py)（`owf_proof.c` 拼接，仅插入一个 helper + 改 4 处调用）。另有 15 个三行包裹 `.c`（`api/aes/faest/greatwall/greatwall_impl/polynomials/polynomials_impl/prgs/quicksilver/small_vole/universal_hash/vector_com/vole_check/vole_commit`）把生成头文件引入各翻译单元。

汇编入口：[asm/aes.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes.S)、[asm/aes_keyexpand.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/aes_keyexpand.S)、[asm/sm3.S](../../../../vendor/ngcc-opt-rva23/sign-13/asm/sm3.S)。配置声明的 ISA 要求：`v`、`zbc`、`zvkned`、`zvksh`。构建警告 0。

## 性能数据

[最终 CSV](../../comparison.csv)保存当前采用实现的逐操作耗时及样本数。CSV 耗时单位为 µs，展示表为 ms。

逐参数端到端均值收益（相对同平台参考基线，均值为分量均值之和的精确比值；逐操作中位数、P95 等统计见 [CSV](../../comparison.csv)）：

| 参数 | 端到端均值提升 | N |
| --- | ---: | ---: |
| GreatWall128f | 21.33x | 90 |
| GreatWall128s | 20.60x | 90 |
| GreatWall192f | 14.78x | 90 |
| GreatWall192s | 21.02x | 90 |
| GreatWall256f | 17.39x | 90 |
| GreatWall256s | 25.56x | 90 |
| GreatWall512f | 5.71x | 90 |
| GreatWall512s | 3.68x | 90 |

`--qualify --samples 30 --batches 3 --workers 1 --cpu 2`，AB/BA 交替，**8/8 全部 `target`**，完整 KAT 8/8 PASS。验证口径与测量条件见[性能入口说明](../../README.md)。

本目录仅发布 README；原始样本与机器可读运行记录保存在工作区外缓存。

## 覆盖扩展与排除

**`GreatWall512f`/`GreatWall512s` 重新纳入（+2 模块）**。上一轮只替换 AES 单块加密时两者实测 **1.01× / 1.00×**，按"无收益不计入采用覆盖"的纪律被排除。本轮打开真正的瓶颈（比特串行 clmul 与 GF 归约）后达 **5.71× / 3.68×**，均超过 3.5× 目标线，故恢复声明并发布。512 级收益低于 128/192/256，因为 SM3 与 `poly512_mul` 的占比更高，而这两处已接近其下界。

**未纳入的剩余点**：`aes_round_function_portable`（OWF 需 after_sbox 中间态，zvkned 单指令整轮不便提取）保持标量；Rijndael-192/256 的 192/256-bit 分组加密 zvkned 不适用；`qs_gf521_mul_constraint` 的 521×521 卷积可上 Karatsuba，但需对 256 字节的 `quicksilver_vec_deg2` 做递归重构与 O(n log n)  scratch，本轮未做。

**内存剖面待刷新**：本轮优化模块已变且新增 2 个参数，已发布的 sign-13 内存行（6 个参数）为上一轮 AES-only 实现的数据，需在板时可用后重采。
