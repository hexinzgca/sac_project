import os
from src.base.base_generator import BaseGenerator
from src.conformer.conformer_generator import ConformerGenerator

class TestTransitionStateCalculator:
    """测试过渡态计算器"""
    
    def setup_method(self):
        """设置测试环境"""
        # 生成基底
        generator = BaseGenerator(facet=(1, 1, 1))
        base_atoms = generator.generate_base(m_atom='Ni')
        
        # 生成构象
        conformer_gen = ConformerGenerator(base_atoms)
        conformer_gen.generate_intermediate_A(cnt=1)
        conformer_gen.generate_intermediate_B(cnt=1)
    
    def test_files_exist(self):
        """测试文件是否存在"""
        # 检查初始和末态文件是否存在
        assert os.path.exists('A1.xyz')
        assert os.path.exists('B1.xyz')
    
    def teardown_method(self):
        """清理测试文件"""
        files_to_clean = ['A1.xyz', 'B1.xyz']
        for file in files_to_clean:
            if os.path.exists(file):
                os.unlink(file)

if __name__ == '__main__':
    test = TestTransitionStateCalculator()
    test.setup_method()
    test.test_files_exist()
    test.teardown_method()
    print("All tests passed!")
