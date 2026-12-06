# kem-01 Aigis-Enc+ — RVV 移植设计笔记（待实现）

基线事实（K3 实测，benchmarks/data/rva23）：enc1 keygen/encaps/decaps ≈ 0.199/0.254/0.287 ms。
aarch64 模板：`vendor/ngcc-opt-aarch64/kem-01/`（ntt_exact.S 287KB 生成式逐层代码、karatsuba.S、vector.S；glue ntt_asm.c/poly_asm.c；替换 /ntt.c /poly.c /kat_test/auxfunc.c /kat_test/drng.c）。

## 参考数学契约

- q=3329，QINV=62209（q^-1 mod 2^16），NTT_DIM=128，PARAM_N=512/1024/2048（enc1/2/3），int16 系数。
- `montgomery_reduce(a32)`：t=(int16)a*QINV（取低 16）；返回 (a32 - t*q)>>16。
- `barrett_reduce(a16)`：标准 Kyber 形式（v=(a*20159+2^15)>>16; a-v*q）。
- ntt()：level 6→1（step=64/32/16/8/4/2），CT 蝶形 t=mont(zeta*a[j+step])，a[j±step]=a[j]±t；zetas[k++] 顺序表（128 项）。末层 step=1（64 对），结果双侧 Barrett。
- invntt()：GS 蝶形 + 末尾 montgomery 缩放（见参考 invntt 尾部常数）。
- poly 点乘：Karatsuba（enc1 mul4 / enc2 mul8 / enc3 mul16），基例 2×2 schoolbook + Montgomery。

## RVV 内核方案（VLEN=256 → SEW=16 16 lane）

1. **step≥16 层（64/32/16）**：块内 j 向量化。zeta 标量广播；乘积需 32-bit 中间量：
   - 方案 A（SEW=32，8 lane）：vsext.vf2 → vmul(zeta) → Montgomery 用 vmul(QINV)/vmul(q)/vsub/vsra16 → vnclip 回 16。指令多但直接。
   - 方案 B（SEW=16 + widening）：vwmul.vx(zeta) → 32-bit 积（LMUL=2 寄存器对）；t=vmul(积低16, QINV)；vwmul(t,q)；vwsub；vsra16；vnclip。参考 jdk-pqc Kyber stub 的 5 指令 Montgomery（vmulh+vmul×2+vmulh+vsub，R=2^16）可借鉴。
   - 建议先做方案 A 正确性基线，再按微基准切换 B。
2. **step=8/4/2 层**：lane 利用率下降；用 vlseg2/段加载或 slide 重组做跨步蝶形，或小层标量（aarch64 模板对末层也是特殊处理）。生成式逐层展开（Python 生成器，参照 sm3.S 做法）。
3. **末层 step=1**：vlseg2e16 偶奇解交织 → 两向量蝶形 + Barrett（vmulh 20159 形式）→ vsseg2e16 回写。
4. **点乘基例**：逐元素 vmul/vwmul + Montgomery，16 lane 满利用率；Karatsuba 递归层保持 C 结构（glue），仅基例与加减向量化。
5. **invntt**：GS 蝶形同构反转 + 末尾缩放常数向量化。

## 验证路径

- 差分 oracle：aarch64 模板 retained/ 目录保留了原始 1/2/3_ntt.c、1/2/3_poly.c 可作对照；K3 上以参考模块输出为基准（api-parity + KAT）。
- 边界：系数全域 ±q 范围、INT16_MIN 角例（montgomery 中间量溢出行为须与参考逐位一致）。
- 测量：enc1/2/3 全参数，30×3 配对 --cpu 2 --qualify。

## 注意

- 参考 ntt.c 含未使用的 immintrin include → tools/compat/riscv stub 已覆盖。
- K3 密码指令 quirk 见 kem-35/README.md（本候选只用基础 V + zvbb，无依赖）。