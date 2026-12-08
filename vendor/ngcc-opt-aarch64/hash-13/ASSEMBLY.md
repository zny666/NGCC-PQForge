# Juzi AArch64 汇编

[English](ASSEMBLY-en.md)

覆盖 `JuziHash-512` 和 `JuziHash-1024`。

`asm/permute.S` 实现完整 24 轮、2048 位置换，
状态位于 16 个调用者保存向量寄存器中。
字节 S 盒使用三个寄存器 `TBL` 半字节 Feistel 阶段。
MDS 使用恒等式 `y_i = x_i ^ total ^ xtime(x_i ^ x_next)` 及向量 GF(256) 归约。
三种字节置换模式使用 `TBL`、`EXT` 和寄存器移动。
轮常数按大端字节顺序提供。

`hash_asm.c` 复用原始位填充和长度序列化。
它保留 IV 注入、512 的海绵注入、1024 的容量反馈和不同输出分支。
原始 API 错误保持不变。仅增加候选本地胶水和实际汇编。

使用 `../hash-03/ASSEMBLY.md` 中的构建命令并指定 `--id hash-13`，
随后以相同基线、优化模块根目录和仓库外 `--output` JSON 路径运行本目录的
`test_assembly.py`。测试入口使用另一个负责目录 `../hash-03` 中的套件；
两者均不使用全局测试写入器。完整 KAT、配对测量和验收规则见该文档。
