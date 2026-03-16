from ase.build import bulk, surface
from ase.constraints import FixAtoms
import numpy as np

class BaseGenerator:
    """基底模板生成器"""
    
    def __init__(self, metal='Cu', facet=(1, 1, 1), layers=4, vacuum=20.0):
        self.metal = metal
        self.facet = facet
        self.layers = layers
        self.vacuum = vacuum
    
    def generate_base(self, m_atom='Ni', supercell=(3, 3, 1)):
        """生成M/Cu[hkl]基底结构
        
        Args:
            m_atom: 替换的金属原子
            supercell: 面内扩胞倍数
            
        Returns:
            atoms: ASE Atoms对象
        """
        # 构建Cu bulk
        bulk_cu = bulk('Cu', 'fcc', a=3.615)
        
        # 构建表面
        surface_cu = surface(bulk_cu, self.facet, layers=self.layers)
        
        # 扩胞
        surface_cu *= supercell
        
        # 添加真空层
        surface_cu.center(vacuum=self.vacuum, axis=2)
        
        # 找到顶层中心原子位置
        positions = surface_cu.get_positions()
        z_coords = positions[:, 2]
        top_layer_mask = z_coords == np.max(z_coords)
        
        # 计算顶层原子的中心位置
        top_positions = positions[top_layer_mask]
        center = np.mean(top_positions[:, :2], axis=0)
        
        # 找到最接近中心的原子
        distances = np.linalg.norm(top_positions[:, :2] - center, axis=1)
        center_index = np.argmin(distances)
        
        # 转换为全局索引
        global_index = np.where(top_layer_mask)[0][center_index]
        
        # 替换为M原子
        symbols = surface_cu.get_chemical_symbols()
        symbols[global_index] = m_atom
        surface_cu.set_chemical_symbols(symbols)
        
        # 固定最底层
        z_coords = surface_cu.get_positions()[:, 2]
        bottom_layer_mask = z_coords == np.min(z_coords)
        constraint = FixAtoms(mask=bottom_layer_mask)
        surface_cu.set_constraint(constraint)
        
        return surface_cu
    
    def save_base(self, atoms, filename):
        """保存基底结构"""
        atoms.write(filename)
