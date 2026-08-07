import pandas as pd
import logging

def validar_columnas(datos):
    columnas_requeridas = ['cliente', 'fecha', 'ventas', 'costo']

    if all(columna in datos.columns for columna in columnas_requeridas):
        logging.info("Columnas correctas")
        return True
    else:
        logging.error("Columnas incorrectas. Se requieren las siguientes columnas: %s", columnas_requeridas)
        return False



def validar_nulos(datos):
    total_nulos = datos.isnull().sum().sum()
    if total_nulos > 0:
        logging.error(f"Existen {total_nulos} valores nulos en el DataFrame")
        return False
    else:
        logging.info("No existen valores nulos en el DataFrame")
        return True


def validar_duplicados(datos):
    total_duplicados = datos.duplicated().sum()
    if total_duplicados > 0:
        logging.warning(f"Existen {total_duplicados} filas duplicadas en el DataFrame")
    else:
        logging.info("No existen filas duplicadas en el DataFrame")


def validar_tipos(datos):
    ventas_convertidas = pd.to_numeric(datos['ventas'], errors='coerce')
    errores_ventas = ventas_convertidas.isnull().sum()

    costo_convertido = pd.to_numeric(datos['costo'], errors='coerce')
    errores_costo = costo_convertido.isnull().sum()

    fecha_convertida = pd.to_datetime(datos['fecha'], errors='coerce')
    errores_fecha = fecha_convertida.isnull().sum()

    if errores_ventas > 0:
        logging.error(f"Existen {errores_ventas} valores invalidos en ventas")
    
    if errores_costo > 0:
        logging.error(f"Existen {errores_costo} valores invalidos en costo")
    
    if errores_fecha > 0:
        logging.error(f"Existen {errores_fecha} valores invalidos en fecha")

    if errores_ventas > 0 or errores_costo > 0 or errores_fecha > 0:
        return False

    logging.info("Tipos de datos validados correctamente")
    return True

def validar_datos(datos):
    columnas_validas = validar_columnas(datos)
    nulos_validos = validar_nulos(datos)

    validar_duplicados(datos)

    tipos_validos = validar_tipos(datos)

    return columnas_validas and nulos_validos and tipos_validos