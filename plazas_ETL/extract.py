# extract.py
import pandas as pd

def load_data(file_path):
    """
    Carga el dataset CSV de plazas de mercado.
    Maneja errores de formato y codificación.
    """
    try:
        df = pd.read_csv(file_path, sep=None, engine='python', encoding='latin1', on_bad_lines='skip')
        print(f"Archivo cargado correctamente. Filas: {len(df)}, Columnas: {len(df.columns)}")
        return df
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return None
