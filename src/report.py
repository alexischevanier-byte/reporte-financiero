import pandas as pd
import logging

def generar_reporte(datos, metricas):
    df_metricas = pd.DataFrame(
        list(metricas.items()),
        columns=['Métrica', 'Valor']
    )

    ruta_salida = "data/output/reporte_financiero.xlsx"


    try:
        with pd.ExcelWriter(ruta_salida, engine='openpyxl') as writer:
            datos.to_excel(
                writer,
                sheet_name='Datos Procesados',
                index=False
            )

            df_metricas.to_excel(
                writer, 
                sheet_name='Métricas', 
                index=False
            )

        logging.info(f"Reporte generado y guardado en: {ruta_salida}")

    except PermissionError:
        logging.error(f"No se puede guardar el archivo '{ruta_salida}'. Verifique que el archivo no esté abierto.")
        raise SystemExit
    

    