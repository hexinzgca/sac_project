from ase import Atoms
from ase.build import molecule
import numpy as np
import random

class ConformerGenerator:
    """构象生成器"""
    
    def __init__(self, base_atoms):
        self.base_atoms = base_atoms
        self.m_position = self._find_m_position()
    
    def _find_m_position(self):
        """找到M原子的位置"""
        symbols = self.base_atoms.get_chemical_symbols()
        for i, symbol in enumerate(symbols):
            if symbol != 'Cu':
                return self.base_atoms.get_positions()[i]
        raise ValueError("No M atom found in base")
    
    def generate_co2_adsorption(self):
        """生成CO2在M上的吸附结构"""
        # 复制基底
        atoms = self.base_atoms.copy()
        
        # 创建CO2分子
        co2 = molecule('CO2')
        
        # 将CO2放置在M原子上方
        co2_pos = self.m_position + np.array([0, 0, 2.0])
        co2.set_positions(co2.get_positions() + co2_pos)
        
        # 合并结构
        atoms.extend(co2)
        
        return atoms
    
    def generate_intermediate_A(self, cnt=1):
        """生成C[*-M]OO..HO[*-Cu]H的中间态"""
        atoms = self.base_atoms.copy()
        
        # 添加COO部分
        coo = Atoms('COO', positions=[
            self.m_position + np.array([0, 0, 1.5]),  # C
            self.m_position + np.array([1.0, 0, 2.0]),  # O1
            self.m_position + np.array([-1.0, 0, 2.0])  # O2
        ])
        
        # 添加HOH部分
        hoh = Atoms('HOH', positions=[
            self.m_position + np.array([2.0, 2.0, 1.5]),  # O
            self.m_position + np.array([2.5, 2.0, 2.0]),  # H1
            self.m_position + np.array([1.5, 2.0, 2.0])   # H2
        ])
        
        atoms.extend(coo)
        atoms.extend(hoh)
        
        # 构象搜索：随机扰动
        for _ in range(10):
            temp_atoms = atoms.copy()
            positions = temp_atoms.get_positions()
            # 只扰动吸附物种
            for i in range(len(self.base_atoms), len(temp_atoms)):
                positions[i] += np.random.normal(0, 0.1, 3)
            temp_atoms.set_positions(positions)
            
            # 保存构象
            temp_atoms.write(f'A{cnt}.xyz')
            cnt += 1
        
        return atoms, cnt
    
    def generate_intermediate_B(self, cnt=1):
        """生成C[*-M]O-O-H...O[*-Cu]H的中间态"""
        atoms = self.base_atoms.copy()
        
        # 添加CO-O-H部分
        cooh = Atoms('COOH', positions=[
            self.m_position + np.array([0, 0, 1.5]),    # C
            self.m_position + np.array([1.0, 0, 2.0]),  # O1
            self.m_position + np.array([0, 1.0, 2.0]),  # O2
            self.m_position + np.array([0, 1.5, 2.5])   # H
        ])
        
        # 添加HOH部分
        hoh = Atoms('HOH', positions=[
            self.m_position + np.array([2.0, -2.0, 1.5]),  # O
            self.m_position + np.array([2.5, -2.0, 2.0]),  # H1
            self.m_position + np.array([1.5, -2.0, 2.0])   # H2
        ])
        
        atoms.extend(cooh)
        atoms.extend(hoh)
        
        # 构象搜索
        for _ in range(10):
            temp_atoms = atoms.copy()
            positions = temp_atoms.get_positions()
            for i in range(len(self.base_atoms), len(temp_atoms)):
                positions[i] += np.random.normal(0, 0.1, 3)
            temp_atoms.set_positions(positions)
            temp_atoms.write(f'B{cnt}.xyz')
            cnt += 1
        
        return atoms, cnt
    
    def generate_intermediate_C(self, cnt=1):
        """生成分离的C[*-M]O-O-H构象 & O[*-Cu]H"""
        atoms = self.base_atoms.copy()
        
        # 添加CO-O-H部分
        cooh = Atoms('COOH', positions=[
            self.m_position + np.array([0, 0, 1.5]),    # C
            self.m_position + np.array([1.0, 0, 2.0]),  # O1
            self.m_position + np.array([0, 1.0, 2.0]),  # O2
            self.m_position + np.array([0, 1.5, 2.5])   # H
        ])
        
        # 添加O-H部分（分离）
        oh = Atoms('OH', positions=[
            self.m_position + np.array([3.0, 0, 1.5]),  # O
            self.m_position + np.array([3.5, 0, 2.0])   # H
        ])
        
        atoms.extend(cooh)
        atoms.extend(oh)
        atoms.write(f'C{cnt}.xyz')
        
        return atoms, cnt + 1
    
    def generate_intermediate_D(self, cnt=1):
        """生成分离的C[*-M]O-O(-H)..HO[*-Cu]H的中间态"""
        atoms = self.base_atoms.copy()
        
        # 添加CO-O部分
        coo = Atoms('COO', positions=[
            self.m_position + np.array([0, 0, 1.5]),    # C
            self.m_position + np.array([1.0, 0, 2.0]),  # O1
            self.m_position + np.array([0, 1.0, 2.0])   # O2
        ])
        
        # 添加H
        h = Atoms('H', positions=[
            self.m_position + np.array([0, 1.5, 2.5])   # H
        ])
        
        # 添加HOH部分
        hoh = Atoms('HOH', positions=[
            self.m_position + np.array([3.0, 0, 1.5]),  # O
            self.m_position + np.array([3.5, 0, 2.0]),  # H1
            self.m_position + np.array([2.5, 0, 2.0])   # H2
        ])
        
        atoms.extend(coo)
        atoms.extend(h)
        atoms.extend(hoh)
        
        # 构象搜索
        for _ in range(10):
            temp_atoms = atoms.copy()
            positions = temp_atoms.get_positions()
            for i in range(len(self.base_atoms), len(temp_atoms)):
                positions[i] += np.random.normal(0, 0.1, 3)
            temp_atoms.set_positions(positions)
            temp_atoms.write(f'D{cnt}.xyz')
            cnt += 1
        
        return atoms, cnt
    
    def generate_intermediate_E(self, cnt=1):
        """生成分离的C[*-M]O...O[*-Cu](-H)-H..O[*-Cu]H的中间态"""
        atoms = self.base_atoms.copy()
        
        # 添加CO部分
        co = Atoms('CO', positions=[
            self.m_position + np.array([0, 0, 1.5]),    # C
            self.m_position + np.array([1.0, 0, 2.0])   # O
        ])
        
        # 添加O-H-H部分
        ohh = Atoms('OHH', positions=[
            self.m_position + np.array([2.0, 1.0, 1.5]),  # O
            self.m_position + np.array([2.5, 1.0, 2.0]),  # H1
            self.m_position + np.array([1.5, 1.0, 2.0])   # H2
        ])
        
        # 添加HOH部分
        hoh = Atoms('HOH', positions=[
            self.m_position + np.array([3.0, -1.0, 1.5]),  # O
            self.m_position + np.array([3.5, -1.0, 2.0]),  # H1
            self.m_position + np.array([2.5, -1.0, 2.0])   # H2
        ])
        
        atoms.extend(co)
        atoms.extend(ohh)
        atoms.extend(hoh)
        
        # 构象搜索
        for _ in range(10):
            temp_atoms = atoms.copy()
            positions = temp_atoms.get_positions()
            for i in range(len(self.base_atoms), len(temp_atoms)):
                positions[i] += np.random.normal(0, 0.1, 3)
            temp_atoms.set_positions(positions)
            temp_atoms.write(f'E{cnt}.xyz')
            cnt += 1
        
        return atoms, cnt
