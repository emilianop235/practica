class Ventas:
    def __init__(self,id_venta,id_empleado,total):
        self.id_venta = id_venta
        self.id_empleado = id_empleado
        self.total = total
        self.estado = "Pendiente"

def crear_ticket(self):
    print(f"Venta ID: {self.id_venta} realizada por Empleado ID: {self.id_empleado} con total de: {self.total}")
    self.estado = "Finalizada"

def cancelar_venta(self):
    self.estado = "Cancelada"
    print(f"Venta ID: {self.id_venta} ha sido cancelada.")

print("---- Ejemplo de uso ---")

venta1 = Ventas(1, 1, 500)
venta1.crear_ticket()
venta1.cancelar_venta()

venta2 = Ventas(2, 2, 300)
venta2.crear_ticket()
venta2.cancelar_venta()

venta3 = Ventas(3, 3, 200)
venta3.crear_ticket()
venta3.cancelar_venta()