from empleado import Empleado

class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre: str, salario_base: float, bono: float):
        super().__init__(nombre, salario_base)
        self.bono = bono
        
    def calcular_salario(self) -> float:
        return self.salario_base + self.bono
        
# emp = EmpleadoTiempoCompleto('Juan',2000,500)
# emp.mostrar_informacion()        
    