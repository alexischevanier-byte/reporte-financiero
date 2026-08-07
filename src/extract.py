import pandas as pd
import logging

def obtener_datos():
    try:
        datos = pd.read_csv('data/input/ventas.csv')
        logging.info("Datos cargados correctamente")
        return datos
    except FileNotFoundError:
        logging.error("Archivo de datos no encontrado., Asegurese de que 'ventas.csv' esté en 'data/input'.")
        raise SystemExit

    
