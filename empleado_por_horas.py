from empleado import Empleado

class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre: str, salario_base: float, horas_trabajadas: int, tarifa_hora: float):
        super().__init__(nombre, salario_base)
        self.horas_trabajadas = horas_trabajadas
        self.tarifa_hora = tarifa_hora
        
    def calcular_salario(self) -> float:
        return self.horas_trabajadas * self.tarifa_hora
    
    # Simulación de la sobrecarga
    def registrar_horas(self, horas: int, extra: bool = False):
        if extra:  # extra == True
            self.horas_trabajadas += int(horas * 1.5)
        else:
            self.horas_trabajadas += horas
            
# emp = EmpleadoPorHoras('Ana', 0, 40, 30)
# emp.mostrar_informacion()