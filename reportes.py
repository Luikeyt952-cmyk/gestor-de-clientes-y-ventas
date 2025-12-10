# reportes.py
from datetime import datetime
from ventas import listar_ventas
from compras import listar_compras


def filtrar_por_mes(registros, mes, anio):
    filtrados = []
    for r in registros:
        fecha = datetime.strptime(r["fecha"], "%Y-%m-%d %H:%M:%S")
        if fecha.month == mes and fecha.year == anio:
            filtrados.append(r)
    return filtrados


def reporte_mensual(mes, anio):
    ventas = listar_ventas()
    compras = listar_compras()

    ventas_mes = filtrar_por_mes(ventas, mes, anio)
    compras_mes = filtrar_por_mes(compras, mes, anio)

    total_ventas = sum(v["total"] for v in ventas_mes)
    total_compras = sum(c["total"] for c in compras_mes)
    ganancia = total_ventas - total_compras

    return {
        "mes": mes,
        "anio": anio,
        "ventas": ventas_mes,
        "compras": compras_mes,
        "total_ventas": total_ventas,
        "total_compras": total_compras,
        "ganancia": ganancia
    }
