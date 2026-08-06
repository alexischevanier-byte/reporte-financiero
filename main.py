from src.extract import obtener_datos
from src.validate import validar_datos
from src.transform import transformar_datos
from src.metrics import calcular_metricas
from src.report import generar_reporte
obtener_datos()
validar_datos()
transformar_datos()
calcular_metricas()
generar_reporte()