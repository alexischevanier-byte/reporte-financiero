from src.extract import obtener_datos
from src.validate import validar_datos
from src.transform import transformar_datos
from src.metrics import calcular_metricas
from src.report import generar_reporte

datos = obtener_datos()

datos_validos = validar_datos(datos)

if datos_validos == False:
    print("Los datos no son válidos. Se detiene el proceso.")
    raise SystemExit
#transformar_datos()
#calcular_metricas()
#generar_reporte()
