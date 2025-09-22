# Definimos la función
def calcular_descuento(monto_total, porcentaje_descuento=10):
    descuento = monto_total * (porcentaje_descuento / 100)
    return descuento

# Programa principal
# Primera llamada: solo con el monto total
monto1 = 100
descuento1 = calcular_descuento(monto1)
print("Compra 1")
print("Monto total:", monto1)
print("Descuento aplicado:", descuento1)
print("Monto final a pagar:", monto1 - descuento1)
print()

# Segunda llamada: con monto total y porcentaje de descuento
monto2 = 200
descuento2 = calcular_descuento(monto2, 20)
print("Compra 2")
print("Monto total:", monto2)
print("Descuento aplicado:", descuento2)
print("Monto final a pagar:", monto2 - descuento2)
