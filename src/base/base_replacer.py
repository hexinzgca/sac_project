from ase.io import read, write
from ase.optimize import BFGS

class BaseReplacer:
    """基底更换器"""
    
    def __init__(self, calculator):
        self.calculator = calculator
    
    def replace_metal(self, input_file, old_metal, new_metal):
        """更换基底中的金属原子
        
        Args:
            input_file: 输入结构文件
            old_metal: 旧金属原子
            new_metal: 新金属原子
            
        Returns:
            atoms: 更换后的结构
        """
        # 读取结构
        atoms = read(input_file)
        
        # 替换金属原子
        symbols = atoms.get_chemical_symbols()
        for i, symbol in enumerate(symbols):
            if symbol == old_metal:
                symbols[i] = new_metal
                break
        atoms.set_chemical_symbols(symbols)
        
        return atoms
    
    def optimize_structure(self, atoms, output_file):
        """优化结构
        
        Args:
            atoms: 原子结构
            output_file: 输出文件
        """
        # 设置计算器
        atoms.set_calculator(self.calculator)
        
        # 优化
        optimizer = BFGS(atoms, trajectory='optimize.traj')
        optimizer.run(fmax=0.05)
        
        # 保存优化后的结构
        atoms.write(output_file)
        
        return atoms
    
    def replace_and_optimize(self, input_file, old_metal, new_metal, output_file):
        """更换金属并优化结构
        
        Args:
            input_file: 输入结构文件
            old_metal: 旧金属原子
            new_metal: 新金属原子
            output_file: 输出文件
        """
        # 更换金属
        atoms = self.replace_metal(input_file, old_metal, new_metal)
        
        # 优化结构
        atoms = self.optimize_structure(atoms, output_file)
        
        return atoms
