import os
import tempfile
from src.base.base_generator import BaseGenerator
from src.conformer.conformer_generator import ConformerGenerator

class TestConformerGenerator:
    """测试构象生成器"""
    
    def setup_method(self):
        """设置测试环境"""
        self.generator = BaseGenerator(facet=(1, 1, 1))
        self.base_atoms = self.generator.generate_base(m_atom='Ni')
        self.conformer_gen = ConformerGenerator(self.base_atoms)
    
    def test_generate_co2_adsorption(self):
        """测试生成CO2吸附结构"""
        atoms = self.conformer_gen.generate_co2_adsorption()
        
        # 检查结构是否包含CO2
        symbols = atoms.get_chemical_symbols()
        assert 'C' in symbols
        assert 'O' in symbols
        assert len([s for s in symbols if s == 'O']) >= 2
    
    def test_generate_intermediate_A(self):
        """测试生成中间态A"""
        atoms, cnt = self.conformer_gen.generate_intermediate_A(cnt=1)
        
        # 检查生成的文件
        assert os.path.exists('A1.xyz')
        assert cnt > 1
        
        # 清理生成的文件
        for i in range(1, cnt):
            if os.path.exists(f'A{i}.xyz'):
                os.unlink(f'A{i}.xyz')
    
    def test_generate_intermediate_B(self):
        """测试生成中间态B"""
        atoms, cnt = self.conformer_gen.generate_intermediate_B(cnt=1)
        
        # 检查生成的文件
        assert os.path.exists('B1.xyz')
        assert cnt > 1
        
        # 清理生成的文件
        for i in range(1, cnt):
            if os.path.exists(f'B{i}.xyz'):
                os.unlink(f'B{i}.xyz')
    
    def test_generate_intermediate_C(self):
        """测试生成中间态C"""
        atoms, cnt = self.conformer_gen.generate_intermediate_C(cnt=1)
        
        # 检查生成的文件
        assert os.path.exists('C1.xyz')
        assert cnt == 2
        
        # 清理生成的文件
        if os.path.exists('C1.xyz'):
            os.unlink('C1.xyz')
    
    def test_generate_intermediate_D(self):
        """测试生成中间态D"""
        atoms, cnt = self.conformer_gen.generate_intermediate_D(cnt=1)
        
        # 检查生成的文件
        assert os.path.exists('D1.xyz')
        assert cnt > 1
        
        # 清理生成的文件
        for i in range(1, cnt):
            if os.path.exists(f'D{i}.xyz'):
                os.unlink(f'D{i}.xyz')
    
    def test_generate_intermediate_E(self):
        """测试生成中间态E"""
        atoms, cnt = self.conformer_gen.generate_intermediate_E(cnt=1)
        
        # 检查生成的文件
        assert os.path.exists('E1.xyz')
        assert cnt > 1
        
        # 清理生成的文件
        for i in range(1, cnt):
            if os.path.exists(f'E{i}.xyz'):
                os.unlink(f'E{i}.xyz')

if __name__ == '__main__':
    test = TestConformerGenerator()
    test.setup_method()
    test.test_generate_co2_adsorption()
    test.test_generate_intermediate_A()
    test.test_generate_intermediate_B()
    test.test_generate_intermediate_C()
    test.test_generate_intermediate_D()
    test.test_generate_intermediate_E()
    print("All tests passed!")
