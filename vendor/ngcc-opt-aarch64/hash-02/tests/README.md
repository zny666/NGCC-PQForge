# AXIS 汇编证据

[English](README-en.md)

三个参数均使用 NEON 布尔 S 盒/更新操作序列，并对循环终结常量流进行 SWAR/TBL 转置。
常量提取支持任意偏移和无符号计数器回绕。

所有参数均通过完整严格清单 KAT，各通过 2,560 个内核用例和 3,096 个公开 API 差分用例。
测试包括全部 1536 个常量流偏移、随机更新操作序列、直至 4096 位的每个 64 位边界、
部分字节、非对齐缓冲、输出哨兵和输入输出重叠。
重叠结果与参考一致。参考实现本身在每参数 621 个测试用例中与非重叠哈希不同；
保留这一既有 API 行为，并在差分收据中单独记录。

最新 56 字节配对探索测量的墙钟中位数收益：512 **3.548x**、
768 **3.448x**、1024 **3.675x**。各档在本机 M4 Pro 上使用三个基线/汇编交替批次，
共 90 个样本，不绑核，单个测量工作进程。
测量时其他 agent 仍在运行；正式验收仍由父任务协调者负责。

证据根目录：`/Users/bytedance/Library/Caches/pqforge-arm-optimization/early-hashes`。
当前收据：`v3/build02/hash-02.build.json`；测试：`v3/test02/verification.json`；
原始/KAT 结果：`v3/evidence/hash-02`。保留全部三次迭代。
完整归档：`archive/evidence.tar.gz`，校验和位于 `archive/archive.json`。

使用 Python 3 运行 `tests/verify.py --build-report <receipt> --output <fresh-cache-directory>`。
生成产物保留在仓库外。
