from src.extract import obtener_datos
from src.validate import validar_datos
from src.transform import transformar_datos
from src.metrics import calcular_metricas
from src.report import generar_reporte
from logger_config import configurar_logging
import logging

def main():
    configurar_logging()
    logging.info("Inicio del pipeline")
    datos = obtener_datos()

    datos_validos = validar_datos(datos)

    if datos_validos == False:
        raise SystemExit

    datos = transformar_datos(datos)

    metricas = calcular_metricas(datos)

    generar_reporte(datos, metricas)

if __name__ == "__main__":
    main()

