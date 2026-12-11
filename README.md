# 昇腾 CANN GlobalAvgPool 算子（Ascend GlobalAvgPool）

基于 Ascend C 实现的 GlobalAvgPool 算子，昇腾 CANN 算子竞赛作品，单人完成。

## 技术栈

- Ascend C
- C++
- 昇腾 910B 平台
- CPU 仿真与真机验证

## 实现要点

- 支持 fp16 与 fp32 双精度
- 覆盖基础、高维、非对齐三类 shape 及 1×1 等边界情况
- 搭建 58 条用例的 golden 数据与 CPU 仿真比对链路
- 经 5 代真机迭代，定位并修复非对齐覆盖问题
- 根因是 DataCopyPad 按 32B 整块写入 UB 造成越界覆盖，改用对齐主块批量搬运加尾部标量读取的双路径方案，新增指令数为 0
- 最终在昇腾 910B 平台 5 个测试点全部通过，误差率 0

## 目录结构

```
kernel.asc              算子核心实现
main.asc                主函数与测试入口
data_utils.h            数据工具
CMakeLists.txt          构建配置
run.sh                  运行脚本
scripts/
  gen_data.py           测试数据生成
  GlobalAvgPool.py      golden 参考实现
  verify_result.py      结果比对
```

## 本人职责

负责 GlobalAvgPool 算子的全部开发、测试用例设计与真机调优。

## 项目性质

工作在 AI 辅助下完成，AI 主要参与算子代码编写调试、golden 用例与测试脚本构造、异常分析与修复方案讨论；本人负责方案设计、精度验证、真机调试与最终验收。
