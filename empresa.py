class Empresa:
    def __init__(self, nombre: str):
        self.nombre = nombre
        
    def pagar_empleado(self, empleado):
        """ Aplica polimorfismo: aceptar cualquier tipo de empleado """
        print(f'Pagando a empleado {empleado.nombre} | Salario calculado {empleado.calcular_salario()}')