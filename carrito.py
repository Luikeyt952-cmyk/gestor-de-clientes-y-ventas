# carrito.py
from productos import obtener_producto, reducir_stock, aumentar_stock

class Carrito:
    def __init__(self):
        self.items = {}

    def agregar(self, nombre, cantidad):
        producto = obtener_producto(nombre)

        if not producto:
            print(f"El producto '{nombre}' no existe.")
            return False

        if producto["stock"] < cantidad:
            print(f"Stock insuficiente. Disponible: {producto['stock']}")
            return False

        if nombre in self.items:
            self.items[nombre]["cantidad"] += cantidad
        else:
            self.items[nombre] = {
                "precio": producto["precio"],
                "cantidad": cantidad
            }

        reducir_stock(nombre, cantidad)
        print(f"Agregado: {cantidad} x {nombre}")
        return True

    def mostrar(self):
        if not self.items:
            print("Carrito vacío")
            return

        total = 0
        print("\nCARRITO")
        for nombre, data in self.items.items():
            subtotal = data["precio"] * data["cantidad"]
            total += subtotal
            print(f"{nombre} | {data['cantidad']} x S/.{data['precio']} = S/.{subtotal}")

        print(f"TOTAL: S/.{total}")
        print("================\n")

    def generar_boleta(self):
        if not self.items:
            return "Carrito vacío."

        boleta = "\n===== BOLETA =====\n"
        total = 0

        for nombre, data in self.items.items():
            subtotal = data["precio"] * data["cantidad"]
            total += subtotal
            boleta += f"{nombre} | {data['cantidad']} x {data['precio']} = {subtotal}\n"

        boleta += f"\nTOTAL A PAGAR: S/.{total}\n"
        boleta += "====================\n"
        return boleta
