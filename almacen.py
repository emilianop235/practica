class almacen:
    def __init__(self, id_producto, producto, num_identificacion, stock):
        self.id_producto = id_producto
        self.producto = producto
        self.num_identificacion = num_identificacion
        self.stock = stock


def agregar_stock(self):
    print("producto registrado: ", self.producto, "con ID: ", self.id_producto, "y número de identificación: ", self.num_identificacion, "con stock de: ", self.stock)

def consultar_stock(self):
    print(f"El stock actual de {self.producto} es: {self.stock}")

print("---- Ejemplo de uso ---")
producto1 = almacen(1, "Laptop", "ABC123", 50)
producto1.agregar_stock()
producto1.consultar_stock()

producto2 = almacen(2, "Smartphone", "DEF456", 100)
producto2.agregar_stock()
producto2.consultar_stock()

producto3 = almacen(3, "Tablet", "GHI789", 30)
producto3.agregar_stock()
producto3.consultar_stock()
