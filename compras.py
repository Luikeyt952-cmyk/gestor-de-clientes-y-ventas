from datetime import datetime
from productos import aumentar_stock

compras = []  


def registrar_compra(nombre, cantidad, costo_unit):
    """Registra compra e incrementa stock automáticamente."""
    total = cantidad * costo_unit

    compra = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nombre": nombre,
        "cantidad": cantidad,
        "costo_unit": costo_unit,
        "total": total
    }

    compras.append(compra)

    aumentar_stock(nombre, cantidad)

    print("Compra registrada correctamente.")


def listar_compras():
    return compras


def total_compras():
    return sum(c["total"] for c in compras)
