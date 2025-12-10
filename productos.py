# productos.py
# Inventario único de repuestos (sistema oficial)

inventario = {
    "Resorte Sanson":        {"precio": 19.50, "stock": 40},
    "Jebe Barra GL125":      {"precio": 5.00,  "stock": 60},
    "Jebe Barra Pulsar":     {"precio": 3.50,  "stock": 50},
    "Pastillas de Freno":    {"precio": 18.00, "stock": 35},
    "Zapatas de Freno":      {"precio": 14.00, "stock": 30},

    "Empaque Motor GL125":   {"precio": 8.00,  "stock": 20},
    "Anillo Piston GL125":   {"precio": 22.00, "stock": 15},
    "Jebe Motor":            {"precio": 5.00,  "stock": 25},

    "Cadena 428H":           {"precio": 45.00, "stock": 12},
    "Piñon 13T":             {"precio": 18.00, "stock": 15},

    "Luz Direccional":       {"precio": 15.00, "stock": 10},
    "Filtro de Aceite":      {"precio": 10.00, "stock": 25},
}

# =========================
# FUNCIONES DEL INVENTARIO
# =========================

def obtener_producto(nombre):
    return inventario.get(nombre)


def reducir_stock(nombre, cantidad):
    if nombre in inventario:
        inventario[nombre]["stock"] -= cantidad


def aumentar_stock(nombre, cantidad):
    if nombre in inventario:
        inventario[nombre]["stock"] += cantidad


def mostrar_inventario():
    return inventario
