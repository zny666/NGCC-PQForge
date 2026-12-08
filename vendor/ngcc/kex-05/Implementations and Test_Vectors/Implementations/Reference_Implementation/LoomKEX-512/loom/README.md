# LOOM-AKE：LoomKEX-512

[English](<README-en.md>)

基于 **Weaver KEM**（[../kem](../kem)）和 **Shuttle SIG**（[../sig](../sig)）的认证密钥交换。公开 API：[api.h](api.h)。

## 构建（本实例）

在 `Implementations/Reference_Implementation` 中执行：

```bash
mkdir -p build && cd build
cmake .. && cmake --build . -j$(nproc)
./bin/KAT_KEX_LoomKEX-512
./bin/test_kex_state_LoomKEX-512
```

## 参数集

| LOOM_MODE | Weaver | Shuttle | 共享秘密（B） |
|-----------|--------|---------|--------|
| 5 | WEAVER-512 (n=512, k=4, q=7681) | SHUTTLE-512 | 64 |

完整线上大小和 KAT 验证见 ../../../README.md (`../../../README.md`)。
