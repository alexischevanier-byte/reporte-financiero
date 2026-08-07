import logging


def calcular_ventas_totales(datos):
    ventas_totales = datos['ventas'].sum()
    return ventas_totales


def calcular_costos_totales(datos):
    costos_totales = datos['costo'].sum()
    return costos_totales


def calcular_utilidad(datos):
    ventas_totales = calcular_ventas_totales(datos)
    costos_totales = calcular_costos_totales(datos)
    utilidad = ventas_totales - costos_totales
    return utilidad


def calcular_margen(datos):
    ventas_totales = calcular_ventas_totales(datos)
    utilidad = calcular_utilidad(datos)

    if ventas_totales != 0:
        margen = (utilidad / ventas_totales) * 100
        return margen
    else:
        return 0


def calcular_ticket_promedio(datos):
    ventas_totales = calcular_ventas_totales(datos)
    cantidad_transacciones = len(datos)

    if cantidad_transacciones != 0:
        ticket_promedio = ventas_totales / cantidad_transacciones
        return ticket_promedio
    else:
        return 0


def calcular_venta_maxima(datos):
    venta_maxima = datos['ventas'].max()
    return venta_maxima


def calcular_numero_ventas(datos):
    numero_ventas = len(datos)
    return numero_ventas

def calcular_cliente_mayor_venta_acumulada(datos):
    cliente_mayor_venta = datos.groupby('cliente')['ventas'].sum().idxmax()
    return cliente_mayor_venta

def calcular_cliente_venta_maxima(datos):
    indice = datos['ventas'].idxmax()
    cliente = datos.loc[indice, 'cliente']
    return cliente


def calcular_metricas(datos):
    ventas_totales = calcular_ventas_totales(datos)
    costos_totales = calcular_costos_totales(datos)
    utilidad = calcular_utilidad(datos)
    margen = calcular_margen(datos)
    ticket_promedio = calcular_ticket_promedio(datos)
    venta_maxima = calcular_venta_maxima(datos)
    numero_ventas = calcular_numero_ventas(datos)
    cliente_mayor_venta = calcular_cliente_mayor_venta_acumulada(datos)
    cliente_venta_maxima = calcular_cliente_venta_maxima(datos)

    logging.info("Metricas calculadas correctamente")
    return {
        "ventas_totales": ventas_totales,
        "costos_totales": costos_totales,
        "utilidad": utilidad,
        "margen": margen,
        "ticket_promedio": ticket_promedio,
        "venta_maxima": venta_maxima,
        "numero_ventas": numero_ventas,
        "cliente_mayor_venta": cliente_mayor_venta,
        "cliente_venta_maxima": cliente_venta_maxima
    }
