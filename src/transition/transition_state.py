from ase.neb import NEB
from ase.optimize import BFGS
from ase.io import read

class TransitionStateCalculator:
    """过渡态计算器"""
    
    def __init__(self, calculator):
        self.calculator = calculator
    
    def calculate_neb(self, initial_file, final_file, n_images=7):
        """使用NEB方法计算过渡态
        
        Args:
            initial_file: 初始结构文件
            final_file: 末态结构文件
            n_images: 中间图像数量
            
        Returns:
            neb: NEB对象
        """
        # 读取初始和末态结构
        initial = read(initial_file)
        final = read(final_file)
        
        # 设置计算器
        initial.set_calculator(self.calculator)
        final.set_calculator(self.calculator)
        
        # 创建NEB对象
        images = [initial] + [initial.copy() for _ in range(n_images-2)] + [final]
        neb = NEB(images)
        
        # 插值生成中间结构
        neb.interpolate()
        
        # 优化
        optimizer = BFGS(neb, trajectory='neb.traj')
        optimizer.run(fmax=0.05)
        
        # 找到过渡态结构（能量最高的图像）
        energies = [image.get_potential_energy() for image in images]
        ts_index = energies.index(max(energies))
        ts_structure = images[ts_index]
        
        # 保存过渡态结构
        ts_filename = f'TST-{initial_file.split(".")[0]}-{final_file.split(".")[0]}.xyz'
        ts_structure.write(ts_filename)
        
        return neb
    
    def get_transition_state(self, initial_file, final_file):
        """获取过渡态结构"""
        neb = self.calculate_neb(initial_file, final_file)
        
        # 找到能量最高的图像
        images = neb.images
        energies = [image.get_potential_energy() for image in images]
        ts_index = energies.index(max(energies))
        ts_structure = images[ts_index]
        
        return ts_structure
