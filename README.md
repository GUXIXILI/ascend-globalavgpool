# 昇腾 CANN GlobalAvgPool 算子（Ascend GlobalAvgPool）

基于 Ascend C 实现的 GlobalAvgPool 算子，昇腾 CANN 算子竞赛作品，单人完成。

## 真机成绩（昇腾 910B）

| 用例 | 结果 | 错误率 | 耗时 |
|---|---|---|---|
| 1 | Pass | 0.00% | 3.58 μs |
| 2 | Pass | 0.00% | 5.60 μs |
| 3 | Pass | 0.00% | 6.27 μs |
| 4 | Pass | 0.00% | 4.40 μs |
| 5 | Pass | 0.00% | 76.07 μs |
| 合计 | **5/5** | — | **95.92 μs** |

从正确性最终版 v11 的 136.33 μs 优化到 95.92 μs，累计降低 29.6%，达标杆的 83.4%。

## 技术要点

- 支持 fp16 与 fp32 双精度，覆盖基础、高维、非对齐三类 shape 及 1×1 等边界情况
- 方案 A 按通道切核：任务单位为单个 (n,c) 通道，NCHW 连续布局下通道内元素在 GM 上物理连续，无跨核归约、无 workspace、无 AtomicAdd
- fp32 标量累加：fp16 上界 65504，两个 65504 相加即饱和，必须转 fp32 累加
- 非对齐修复：仅当本轮元素数不是 32B 对齐时，拆成「对齐主块批量搬运 + 尾部标量读取」，避免 DataCopyPad 按 32B 整块写入造成越界覆盖
- v16 提速：tile 上限从 8192 提到 16320（= 255×64，卡在 repeatTime 的 uint8_t 上限内），case5 轮次 128 降到 65；fp32 路径按 dtype 只分配 8 个 float
- 全部元素偏移用 int64_t，规避索引 32 位上限

## 目录结构

```
kernel.asc              算子最终实现（36KB / 619 行，v16 提交版）
kernel_nocomment.asc    去注释版
main.asc                本地测试 main
data_utils.h            数据工具
CMakeLists.txt          构建配置
run.sh                  运行脚本
scripts/
  gen_data.py           测试数据生成
  GlobalAvgPool.py      golden 参考实现
  verify_result.py      结果比对
docs/
  kernel_v16_BEST.asc   v16 最佳版备份（与 kernel.asc 逐字节相同）
  版本说明.md           最佳提交版本说明与真机成绩
  提速记录_v16.md       v14 到 v16 的优化过程
  提交说明.md           竞赛提交说明
  版本记录.md           版本谱系
```

## 版本谱系

| 版本 | 总耗时 | 说明 |
|---|---|---|
| v11 | 136.33 μs | 正确性最终版 |
| v12 | 102.06 μs | MTE 与 Vector 流水 |
| v13 | 96.91 μs | 批量多通道归约 |
| v14 / v15 | 97.4 / 97.7 μs | 平台期 |
| **v16** | **95.92 μs** | 提交版本 |

## 本人职责

负责 GlobalAvgPool 算子的方案设计、实现、精度验证、真机调优与提交。

## 项目性质

工作在 AI 辅助下完成，AI 参与算子代码编写调试、golden 用例与测试脚本构造、异常分析与修复方案讨论；本人负责方案决策、边界条件判断、真机验证与验收。
