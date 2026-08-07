import pandas as pd
import logging

def transformar_fechas(datos):
    datos['fecha'] = pd.to_datetime(datos['fecha'], format='%Y-%m-%d')
    return datos

def convertir_tipos(datos):
    datos['ventas'] = pd.to_numeric(datos['ventas']).astype(float)
    datos['costo'] = pd.to_numeric(datos['costo']).astype(float)
    return datos


def limpiar_textos(datos):
    datos['cliente'] = datos['cliente'].str.strip().str.title()
    return datos


def eliminar_duplicados(datos):
    datos = datos.drop_duplicates()
    datos = datos.reset_index(drop=True)
    return datos


def transformar_datos(datos):
    datos = transformar_fechas(datos)
    datos = convertir_tipos(datos)
    datos = limpiar_textos(datos)
    datos = eliminar_duplicados(datos)

    logging.info("Datos transformados correctamente")
    return datos