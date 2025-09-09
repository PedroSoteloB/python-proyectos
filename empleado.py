from abc import ABC, abstractmethod

class Empleado(ABC):
    def __init__(self, nombre: str, salario_base: float):
        self.nombre = nombre
        self.salario_base = salario_base
    
    @abstractmethod    
    def calcular_salario(self) -> float:
        """ Debe ser implementado en las clases derivadas """
        pass
        
    def mostrar_informacion(self):
        print (f'Empleado: {self.nombre} | Salario base: {self.salario_base}')
        
if '__name__' == '__main__':
    obj = Empleado('Juan', 1000)
    obj.mostrar_informacion()