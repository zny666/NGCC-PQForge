# 实际选择、调用与范围

Makefile 的 BiT-128 reference 使用 drng/fips202/ntt/packing/parabola/poly/precomp C，以及 common sample/sign/spectral/symmetric/signature_api/polyvec_ref/signature_codec_128。源码列表和完整编译依赖见 raw/installed-compile-commands.json、raw/candidate-compile-commands.json、raw/dependency-manifest.json。

keygen：S1 采样及 spectral 拒绝后，polyvecl_to_ntt → poly_to_ntt → ntt_forward；矩阵乘：dot3_raw → basemul_raw、三项累加 → montgomery_lift → inverse。
sign：公共向量预先 forward；每次 proposal/rejection 重试执行 y1/y0 forward 与矩阵乘，再 challenge/sparse 乘法、parabola/高位/编码拒绝。verify：z/public forward、矩阵乘、hint/hash 比较。上述是静态实际调用链，本轮未做运行时热点占比采样。

BiT-128 q=7681、N=256、K=L=3。forward 从规范 [0,q) 开始，三层依次 <2q、<3q、<4q；第 3、6、8 层归约。inverse 两层分组的 U<q 或 <2q，V<q；差值加 2q 后 <4q，第 2、4、6 层归约，末层乘 256。dot3/subtract/lift 允许负代表，保持参考 C 和两次 Montgomery 修正。

仅 t>=8 调用 .S，每块处理 8 个 int16_t，接口 (u,v,twiddle,count,reduce_layer)。count 是 8 的正倍数，u/v 分离；段长、twiddle、归约标志均公开。每次 forward/inverse 保留 384 个短层标量 butterfly，640 个长层 butterfly 进入 NEON。
SMULL 计算有符号乘积，低 16 位乘 -7679 后 UMULL 计算无符号 radix 修正，有符号结果在 int16_t 范围内执行两次固定 q 修正。叶函数只用 x0-x5 与 v0-v6/v16-v20，不使用 x18、不触碰 callee-saved SIMD/整数寄存器、不分配栈，不依赖超 2 字节对齐。

pk=1264、sk=1696、signature=1440 字节。签名编码、种子调度、拒绝行为和全部 API 参考文件保持冻结字节。父级后续发布 HEAD 不改变本次基线与 runner。
