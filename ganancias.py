
from ventas import total_ventas
from compras import total_compras

def ganancia_total():
    return total_ventas() - total_compras()
