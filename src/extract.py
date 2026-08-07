import pandas as pd

def obtener_datos():
    try:
        datos = pd.read_csv('data/input/ventas.csv')
        return datos
    except FileNotFoundError:
        print("Archivo de datos no encontrado. Asegúrese de que 'ventas.csv' esté en la carpeta 'data/input'.")
        raise SystemExit

    
