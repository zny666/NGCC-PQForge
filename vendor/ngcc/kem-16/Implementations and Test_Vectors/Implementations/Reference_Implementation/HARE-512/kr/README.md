# HARE-512 / KR / 参考实现

[English](README-en.md)

当前使用的 HARE v1.5 KR `[51,41]_2` 覆盖码后端。

## 作用

使用共享 Reference 核心及 API_PKC 辅助接口的可移植 ISO C99 实现。

API 算法名称：`HARE-512-kr`。

## 公共 API 大小

| 字段 | 字节 |
|---|---:|
| 公钥 | 21812 |
| 展开私钥 | 22004 |
| 密文 | 39294 |
| 共享秘密 | 64 |

展开私钥布局为 `ekKEM || dkPKE || sigma || seedKEM`。仅种子重建大小为 `64` 字节，但此实现采用上述展开 API 布局。

## 主要参数

| 参数 | 值 |
|---|---:|
| `PARAM_N` | 173981 |
| `PARAM_K`（字节） | 64 |
| `PARAM_OMEGA = PARAM_OMEGA_R` | 259 |
| `PARAM_OMEGA_E` | 449 |
| `PARAM_N1` | 151 |
| `PARAM_N2` | 1152 |
| `PARAM_L1 = PARAM_N1 * PARAM_N2` | 173952 |
| `PARAM_ALPHA` | 13 |
| `PARAM_COMP_N` | 51 |
| `PARAM_COMP_K` | 41 |
| 覆盖半径 | 2 |

## 文件

```text
api.h                         public KEM byte sizes and instance name
parameters.h                  HARE instance parameters and derived sizes
reed_solomon.h                parameter-derived Reed-Solomon declarations
KEM_AlgorithmInstance.c/.h    API_PKC-facing wrapper functions
```
