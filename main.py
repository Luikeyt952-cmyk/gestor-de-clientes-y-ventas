from carrito import Carrito
from productos import mostrar_inventario
from ventas import listar_ventas, total_ventas
from compras import registrar_compra, listar_compras, total_compras
from ganancias import ganancia_total
from datetime import datetime
from reportes import reporte_mensual

hoy = datetime.now()
reporte = reporte_mensual(hoy.month, hoy.year)

print("=== INVENTARIO ===")
print(mostrar_inventario())

#REGISTRAR COMPRAS (INGRESO DE STOCK) 
registrar_compra("Resorte Sanson", 10, 8.00)   
registrar_compra("Jebe Barra GL125", 20, 1.50)

#VENTAS
carrito = Carrito()
carrito.agregar("Resorte Sanson", 2)
carrito.agregar("Jebe Barra GL125", 3)

carrito.mostrar()
print(carrito.generar_boleta())

#REPORTES 
print("\n=== HISTORIAL DE VENTAS ===")
print(listar_ventas())

print("\n=== HISTORIAL DE COMPRAS ===")
print(listar_compras())

print("\nTOTAL VENTAS: S/.", total_ventas())
print("TOTAL COMPRAS: S/.", total_compras())
print("GANANCIA TOTAL: S/.", ganancia_total())

print("\n======= REPORTE MENSUAL =======")
print(f"Mes: {reporte['mes']}  Año: {reporte['anio']}")
print("TOTAL VENTAS: S/.", reporte["total_ventas"])
print("TOTAL COMPRAS: S/.", reporte["total_compras"])
print("GANANCIA: S/.", reporte["ganancia"])

print("\nDETALLE DE VENTAS DEL MES:")
for v in reporte["ventas"]:
    print(v)

print("\nDETALLE DE COMPRAS DEL MES:")
for c in reporte["compras"]:
    print(c)

