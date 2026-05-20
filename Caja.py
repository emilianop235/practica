class Caja:
    def __init__(self,id_caja,numero_caja):
        self.id_caja = id_caja
        self.numero_caja = numero_caja
        self.saldo = 0.0
        self.estado = "Cerrada"
    
def abrir_caja(self,self_inicio):
    self.saldo = self_inicio
    self.estado = "Abierta"
    print(f"Caja {self.numero_caja} abierta con saldo inicial de: {self.saldo}")

def cerrar_caja(self,ventas):
    self.saldo += ventas
    self.estado = "Cerrada"
    print(f"Caja {self.numero_caja} cerrada con saldo final de: {self.saldo}")

print("---- Ejemplo de uso ---")
caja1 = Caja(1, "Caja Principal")
caja1.abrir_caja(1000)
caja1.cerrar_caja(500)

caja2 = Caja(2, "Caja Secundaria")
caja2.abrir_caja(500)
caja2.cerrar_caja(200)

caja3 = Caja(3, "Caja de Emergencia")
caja3.abrir_caja(200)
caja3.cerrar_caja(50)