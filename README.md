# COORR单原子催化机制计算工作流

基于ASE实现的COORR（CO2还原反应）单原子催化机制计算工作流。

## 功能模块

1. **基底模板构建**：M/Cu[hkl]结构生成
2. **构象生成**：CO2吸附和各中间态构象搜索
3. **过渡态计算**：NEB方法计算过渡态
4. **基底更换**：M1→M2的结构转换和优化

## 目录结构

- `src/`：源代码目录
  - `base/`：基底模板相关代码
  - `conformer/`：构象生成相关代码
  - `transition/`：过渡态计算相关代码
  - `utils/`：工具函数
- `tests/`：测试目录
- `examples/`：示例脚本
- `calculators/`：计算器配置

## 依赖

- ASE (Atomic Simulation Environment)
- Mattersim (或其他DFT计算器)

## 快速开始

1. 安装依赖
2. 运行示例脚本
3. 查看生成的结构文件
