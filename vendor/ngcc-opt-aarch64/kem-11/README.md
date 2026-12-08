# COMPASS-KEM AArch64

[English](README-en.md)

覆盖层结合精确的八 lane 16 位 Montgomery/Barrett 算术与私有矩阵 XOF 流。
要求 AdvSIMD 和 FEAT_SHA3。

算术保留参考的每个 int16 窄化边界。固定有界乘数使用 SQDMULH/SHSUB；
可变乘积使用宽化乘法，包括 `-32768 * -32768` 角例。
最后逆变换阶段融合缩放乘法。
精确别名保留前驱的先载入后存储契约，部分重叠使用之前的内核。

矩阵生成仅计算未修改拒绝采样器实际消耗的 SM3 摘要。
它保留跨 504/1008/168 字节请求的摘要延续，
并在每个参考块处重新启动 13 位采样器。
序列化、种子与 nonce 顺序、公开 XOF、随机数生成和拒绝共享秘密派生均保留既有实现。
适配器继续忽略声明的输入长度；调用者必须提供物理上完整的输入缓冲。

两次串行运行使用三个交替批次，每批 30 个样本，
包含墙钟和进程 CPU 时间、确定性公开输出检查及完整冻结 KAT 账本。
确认的端到端墙钟加速比：

| 参数 | 参考 | 已发布前驱 |
| --- | ---: | ---: |
| COMPASS-KEM-128 | 9.536× | 4.868× |
| COMPASS-KEM-256 | 11.697× | 6.089× |
| COMPASS-KEM-384 | 6.041× | 2.890× |
| COMPASS-KEM-512 | 6.004× | 2.958× |

四个参数均通过独立整数、SM3、XOF、DRNG 和矩阵模型；
完整协议字节比较、变异密文拒绝、别名、偏移 0–15 的保护页和被调用者保存寄存器检查。
这些测量描述 Apple M4 Pro 上完整公开 KEM 操作总耗时，每样本执行一次协议。

使用 `tools/arm_optimization.py build --id kem-11
--jobs 14 --work <fresh-work> --output <fresh-build>` 生成新构建收据。
复现检查：

```bash
python3 vendor/ngcc-opt-aarch64/kem-11/tests/verify.py \
  --build-report <fresh-build>/kem-11.build.json \
  --predecessor-plan <pinned-predecessor-plan.json> \
  --baseline <frozen-reference-modules> \
  --harness <ngcc-kat> \
  --output <fresh-evidence-directory>
```

前驱计划包含 `profiles` 数组，为每个独立构建前驱记录 `label`、
`optimized_path` 和 `sha256`。
驱动接受显式库，记录完整字节记录，运行完整冻结 KEM 账本，不进行计时或发布。
