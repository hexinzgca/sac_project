import os
from ase.calculators.calculator import Calculator, all_changes

class CalculatorWrapper(Calculator):
    """计算器包装器，统一接口"""
    implemented_properties = ['energy', 'forces']
    
    def __init__(self, calculator_type='mattersim', **kwargs):
        super().__init__()
        self.calculator_type = calculator_type
        self.kwargs = kwargs
        self.calculator = self._init_calculator()
    
    def _init_calculator(self):
        """初始化具体的计算器"""
        if self.calculator_type == 'mattersim':
            try:
                from mattersim import Mattersim
                return Mattersim(**self.kwargs)
            except ImportError:
                print("Mattersim not found, using EMT as fallback")
                from ase.calculators.emt import EMT
                return EMT()
        elif self.calculator_type == 'emt':
            from ase.calculators.emt import EMT
            return EMT()
        else:
            raise ValueError(f"Unsupported calculator type: {self.calculator_type}")
    
    def calculate(self, atoms=None, properties=['energy', 'forces'], system_changes=all_changes):
        """执行计算"""
        super().calculate(atoms, properties, system_changes)
        self.calculator.calculate(atoms, properties, system_changes)
        self.results = self.calculator.results
