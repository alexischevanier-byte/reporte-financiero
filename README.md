# Reporte Financiero Automatizado

Pipeline de datos desarrollado en Python para automatizar el procesamiento
de información financiera desde un archivo CSV hasta la generación de un
reporte en Excel.

El proceso realiza extracción, validación, transformación y análisis de los
datos, calcula métricas financieras y genera un reporte final con los datos
procesados y los principales indicadores.

## Tecnologías

- **Python:** desarrollo y automatización del pipeline.
- **Pandas:** procesamiento, validación y transformación de datos.
- **OpenPyXL:** generación de reportes en Excel.
- **Logging:** registro y trazabilidad de las ejecuciones.
- **Git:** control de versiones.
- **GitHub:** repositorio y gestión del código.

## Arquitectura del pipeline

CSV → Extract → Validate → Transform → Metrics → Report → Excel

- **Extract:** carga los datos desde el archivo CSV.
- **Validate:** valida estructura, valores nulos, duplicados y tipos de datos.
- **Transform:** estandariza fechas, tipos de datos y textos, y elimina duplicados.
- **Metrics:** calcula los principales indicadores financieros.
- **Report:** genera el reporte final en formato Excel.

## Estructura del proyecto

```text
reporte-financiero/
│
├── data/
│   ├── input/
│   │   └── ventas.csv
│   └── output/
│       └── reporte_financiero.xlsx
│
├── logs/
│   └── pipeline.log
│
├── src/
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   ├── metrics.py
│   └── report.py
│
├── main.py
├── logger_config.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Módulos principales

- `main.py`: punto de entrada y coordinación del pipeline.
- `extract.py`: extracción de los datos de entrada.
- `validate.py`: validación de calidad y estructura de los datos.
- `transform.py`: limpieza y transformación de la información.
- `metrics.py`: cálculo de métricas financieras.
- `report.py`: generación del reporte final en Excel.
- `logger_config.py`: configuración del sistema de logging.
- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.

## Instalación

1. Clonar el repositorio:

```bash
git clone <URL-DEL-REPOSITORIO>
```

2. Acceder a la carpeta del proyecto:

```bash
cd reporte-financiero
```

3. Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución

Colocar el archivo de entrada `ventas.csv` dentro de:

```text
data/input/
```

Después ejecutar el pipeline desde la raíz del proyecto:

```bash
python main.py
```

El pipeline procesará automáticamente las etapas de extracción, validación, transformación, cálculo de métricas y generación del reporte.

El archivo resultante se generará en:

```text
data/output/reporte_financiero.xlsx
```
## Validaciones y manejo de errores

Antes de realizar las transformaciones y cálculos, el pipeline ejecuta diferentes controles de calidad sobre los datos de entrada:

- Validación de columnas requeridas.
- Detección de valores nulos.
- Detección de registros duplicados.
- Validación de valores numéricos en ventas y costos.
- Validación del formato de fechas.

Los errores críticos detienen la ejecución para evitar generar resultados con información inválida, mientras que situaciones corregibles, como registros duplicados, se registran como advertencias y se solucionan durante la transformación.

El pipeline también controla errores relacionados con archivos:

- `FileNotFoundError`: archivo de entrada no encontrado.
- `PermissionError`: imposibilidad de generar el reporte cuando el archivo de salida está abierto.

Las ejecuciones quedan registradas mediante logging en:

`logs/pipeline.log`

Los eventos se clasifican utilizando los niveles `INFO`, `WARNING` y `ERROR`.

## Métricas generadas

El pipeline calcula automáticamente los siguientes indicadores:

- Ventas totales.
- Costos totales.
- Utilidad.
- Margen de utilidad.
- Ticket promedio.
- Venta máxima.
- Número de ventas.
- Cliente con mayor venta acumulada.
- Cliente asociado a la venta individual más alta.

## Resultado generado

Al finalizar correctamente la ejecución, el pipeline genera el archivo:

`data/output/reporte_financiero.xlsx`

El reporte contiene dos hojas:

- **Datos Procesados:** información original después de aplicar las transformaciones, estandarización de tipos y eliminación de duplicados.
- **Métricas:** resumen de los principales indicadores financieros calculados por el pipeline.

Los archivos generados dentro de `data/output/` no se almacenan en el repositorio, ya que pueden reproducirse ejecutando nuevamente el pipeline.

## Objetivo del proyecto

Este proyecto fue desarrollado como práctica de construcción de pipelines de datos con Python, aplicando principios de modularidad, validación de datos, manejo de excepciones, logging y control de versiones con Git.
