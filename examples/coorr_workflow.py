#!/usr/bin/env python3
"""COORR单原子催化机制计算工作流示例"""

import os
import sys

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.base.base_generator import BaseGenerator
from src.conformer.conformer_generator import ConformerGenerator
from src.base.base_replacer import BaseReplacer
from calculators.calculator_wrapper import CalculatorWrapper

def main():
    """主函数"""
    # 1. 生成基底结构
    print("Step 1: 生成基底结构")
    generator = BaseGenerator(facet=(1, 1, 1))
    base_atoms = generator.generate_base(m_atom='Ni')
    base_atoms.write('base_Ni.xyz')
    print(f"生成基底结构: base_Ni.xyz")
    
    # 2. 生成构象
    print("\nStep 2: 生成构象")
    conformer_gen = ConformerGenerator(base_atoms)
    
    # 生成CO2吸附结构
    co2_ads = conformer_gen.generate_co2_adsorption()
    co2_ads.write('CO2_ads.xyz')
    print(f"生成CO2吸附结构: CO2_ads.xyz")
    
    # 生成中间态A
    print("生成中间态A...")
    _, cnt_a = conformer_gen.generate_intermediate_A(cnt=1)
    
    # 生成中间态B
    print("生成中间态B...")
    _, cnt_b = conformer_gen.generate_intermediate_B(cnt=1)
    
    # 生成中间态C
    print("生成中间态C...")
    _, cnt_c = conformer_gen.generate_intermediate_C(cnt=1)
    
    # 生成中间态D
    print("生成中间态D...")
    _, cnt_d = conformer_gen.generate_intermediate_D(cnt=1)
    
    # 生成中间态E
    print("生成中间态E...")
    _, cnt_e = conformer_gen.generate_intermediate_E(cnt=1)
    
    # 3. 基底更换
    print("\nStep 3: 基底更换")
    calculator = CalculatorWrapper(calculator_type='emt')
    replacer = BaseReplacer(calculator)
    
    # 更换Ni为Cu
    print("将Ni更换为Cu...")
    replacer.replace_and_optimize('base_Ni.xyz', 'Ni', 'Cu', 'base_Cu.xyz')
    
    # 更换中间态结构
    print("更换中间态结构...")
    for i in range(1, cnt_a):
        if os.path.exists(f'A{i}.xyz'):
            replacer.replace_and_optimize(f'A{i}.xyz', 'Ni', 'Cu', f'A{i}_Cu.xyz')
    
    for i in range(1, cnt_b):
        if os.path.exists(f'B{i}.xyz'):
            replacer.replace_and_optimize(f'B{i}.xyz', 'Ni', 'Cu', f'B{i}_Cu.xyz')
    
    print("工作流执行完成！")

if __name__ == '__main__':
    main()
