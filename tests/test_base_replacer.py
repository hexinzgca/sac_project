import os
from src.base.base_generator import BaseGenerator
from src.base.base_replacer import BaseReplacer
from calculators.calculator_wrapper import CalculatorWrapper

class TestBaseReplacer:
    """测试基底更换器"""
    
    def setup_method(self):
        """设置测试环境"""
        # 生成基底
        generator = BaseGenerator(facet=(1, 1, 1))
        base_atoms = generator.generate_base(m_atom='Ni')
        base_atoms.write('base_Ni.xyz')
        
        # 创建计算器
        self.calculator = CalculatorWrapper(calculator_type='emt')
        self.replacer = BaseReplacer(self.calculator)
    
    def test_replace_metal(self):
        """测试更换金属原子"""
        atoms = self.replacer.replace_metal('base_Ni.xyz', 'Ni', 'Cu')
        
        # 检查金属是否更换成功
        symbols = atoms.get_chemical_symbols()
        assert 'Cu' in symbols
    
    def test_replace_and_optimize(self):
        """测试更换金属并优化结构"""
        self.replacer.replace_and_optimize('base_Ni.xyz', 'Ni', 'Cu', 'base_Cu.xyz')
        
        # 检查输出文件是否存在
        assert os.path.exists('base_Cu.xyz')
    
    def teardown_method(self):
        """清理测试文件"""
        files_to_clean = ['base_Ni.xyz', 'base_Cu.xyz', 'optimize.traj']
        for file in files_to_clean:
            if os.path.exists(file):
                os.unlink(file)

if __name__ == '__main__':
    test = TestBaseReplacer()
    test.setup_method()
    test.test_replace_metal()
    test.test_replace_and_optimize()
    test.teardown_method()
    print("All tests passed!")
