class Empleado:
    def __init__(self, id_empleado, nombre, apellido, puesto):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.apellido = apellido
        self.puesto = puesto

def alta(self):
    print(f"Empleado {self.nombre} {self.apellido} con ID {self.id_empleado} ha sido dado de alta como {self.puesto}.")   


def calcular_nomina(self,pago_por_dia, dias_trabajados):
    nomina = pago_por_dia * dias_trabajados
    print(f"La nómina de {self.nombre} {self.apellido} es: {nomina}")
    return nomina


print("---- Ejemplo de uso ---")

empleado1 = Empleado(1, "emilio", "Pérez", "Desarrollador")
empleado1.alta()
empleado1.calcular_nomina(100, 20)

empleado2 = Empleado(2, "Ana", "García", "Diseñadora")
empleado2.alta()
empleado2.calcular_nomina(80, 22)

empleado3 = Empleado(3, "Luis", "Martínez", "Analista")
empleado3.alta()
empleado3.calcular_nomina(90, 18)