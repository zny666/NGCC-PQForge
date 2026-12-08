# AFS-TrEDM 汇编证据

[English](README-en.md)

三个参数模块使用原生 ARX S 盒和展开的 GF(32) Cauchy MDS XOR 网络。
非线性层通过 NEON 处理四个 lane。
公开轮常数在源码中一次性派生；超出 24 轮表的轮次保留原始 SplitMix64 派生。

所有参数均通过完整严格清单 KAT，各通过 4,653 个内核用例和 3,096 个公开 API 差分用例。
测试覆盖直至 4096 位的每个 64 位边界、部分字节、非对齐缓冲、
输出哨兵、重叠、全部六个线性方向和轮次范围回绕。

最新 56 字节配对探索测量的墙钟中位数收益：512 **2.999x**、
768 **3.219x**、1024 **3.521x**。各档在本机 M4 Pro 上使用三个基线/汇编交替批次，
共 90 个样本，不绑核，单个测量工作进程。
测量时其他 agent 仍在运行；正式验收仍由父任务协调者负责。

证据根目录：`/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`。
当前收据：`v3/build01/hash-01.build.json`；测试：`v3/test01/verification.json`；
原始/KAT 结果：`v3/evidence/hash-01`。保留 `v1`、`v2` 和 `v3` 三次迭代。
完整归档：`archive/evidence.tar.gz`，校验和位于 `archive/archive.json`。

在候选覆盖层目录中使用 Python 3 运行
`tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`。
构建输出和测试产物放在仓库外。冻结基线始终只读。
