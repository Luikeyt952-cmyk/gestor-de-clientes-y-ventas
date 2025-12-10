
from datetime import datetime
from productos import obtener_producto, reducir_stock

ventas = []  


def registrar_venta(productos_vendidos, total):
    """Guarda una venta con fecha."""
    venta = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "productos": productos_vendidos,
        "total": total
    }
    ventas.append(venta)
    print("Venta registrada correctamente.")


def listar_ventas():
    return ventas


def total_ventas():
    return sum(v["total"] for v in ventas)

def vender_directo(nombre, cantidad):
    producto = obtener_producto(nombre)

    if not producto:
        print("Producto no existe.")
        return False

    if producto["stock"] < cantidad:
        print("Stock insuficiente.")
        return False

    total = producto["precio"] * cantidad
    reducir_stock(nombre, cantidad)

    registrar_venta(
        [{"nombre": nombre, "precio": producto["precio"], "cantidad": cantidad, "subtotal": total}],
        total
    )

    return True
