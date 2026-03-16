import os
import tempfile
from src.base.base_generator import BaseGenerator

class TestBaseGenerator:
    """测试基底生成器"""
    
    def test_generate_base(self):
        """测试生成基底结构"""
        generator = BaseGenerator(facet=(1, 1, 1))
        atoms = generator.generate_base(m_atom='Ni')
        
        # 检查结构是否正确生成
        assert len(atoms) > 0
        assert 'Ni' in atoms.get_chemical_symbols()
        assert 'Cu' in atoms.get_chemical_symbols()
        
        # 检查真空层
        cell = atoms.get_cell()
        assert cell[2, 2] > 20
    
    def test_save_base(self):
        """测试保存基底结构"""
        generator = BaseGenerator(facet=(1, 1, 1))
        atoms = generator.generate_base(m_atom='Ni')
        
        # 保存到临时文件
        with tempfile.NamedTemporaryFile(suffix='.xyz', delete=False) as tmp:
            temp_file = tmp.name
        
        generator.save_base(atoms, temp_file)
        
        # 检查文件是否存在
        assert os.path.exists(temp_file)
        assert os.path.getsize(temp_file) > 0
        
        # 清理临时文件
        os.unlink(temp_file)

if __name__ == '__main__':
    test = TestBaseGenerator()
    test.test_generate_base()
    test.test_save_base()
    print("All tests passed!")
