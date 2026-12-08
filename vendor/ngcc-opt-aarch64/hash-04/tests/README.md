# CHAMP 汇编证据

[English](README-en.md)

两个参数均使用原生 UMULH 乘法和精确保留进位的伪梅森归约。
CHAMP-512 使用仅寄存器的 Comba 内核。
胶水保留参考矩阵遍历和序列化，使用 Fermat 加法链，并通过前缀积让四个元素共享一次求逆。
零元素保持为零。

两个参数均通过完整严格清单 KAT，各通过 8,290 个内核用例和 3,096 个公开 API 差分用例。
模乘同时对照标量参考和 Python 整数算术检查，包括规范边界值、
平方形式操作数及输出输入别名。公开测试包括直至 4096 位的每个 64 位边界、
部分字节、非对齐缓冲、输出哨兵和重叠缓冲。

最新 56 字节配对探索测量的墙钟中位数收益：512 **3.839x**、1024 **5.144x**。
各档在本机 M4 Pro 上使用三个基线/汇编交替批次，共 90 个样本，不绑核，
单个测量工作进程。测量时其他 agent 仍在运行；正式验收仍由父任务协调者负责。

证据根目录：`/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`。
当前收据：`v3/build04/hash-04.build.json`；测试：`v3/test04/verification.json`；
原始/KAT 结果：`v3/evidence/hash-04`。保留全部三次迭代。
完整归档：`archive/evidence.tar.gz`，校验和位于 `archive/archive.json`。

使用 Python 3 运行 `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`。
生成产物保留在仓库外。
