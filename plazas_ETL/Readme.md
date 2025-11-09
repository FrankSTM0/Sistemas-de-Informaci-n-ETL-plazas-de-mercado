# Sistema de Información: Plazas de Mercado en Bogotá

## Descripción
Este proyecto implementa un flujo ETL (Extract, Transform, Load) para analizar los datos públicos de las **plazas de mercado de Bogotá**.  
Forma parte de una propuesta de sistema de información comercial para la toma de decisiones basada en datos.

El sistema:
- Recolecta datos desde un archivo CSV.
- Limpia, transforma y normaliza la información.
- Genera estadísticas por localidad.
- Visualiza los resultados mediante gráficos.

---

## Estructura del proyecto

plazas_ETL/
│
├── main.py # flujo principal
├── extract.py # extracción de datos
├── transform.py # limpieza y normalización
├── analyze.py # análisis y generación de métricas
├── visualize.py # creación de gráficos
└── utils.py # utilidades comunes


---

## Requisitos
- Python 3.9 o superior  
- Librerías del archivo `requirements.txt`

Instalar dependencias:

pip install -r requirements.txt
