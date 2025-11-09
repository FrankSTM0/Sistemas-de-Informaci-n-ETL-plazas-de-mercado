# transform.py
import pandas as pd

def clean_data(df):
    """
    Limpia y normaliza los datos del DataFrame.
    """
    # Normalizar nombres de columnas
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # Eliminar duplicados
    df = df.drop_duplicates()

    # Eliminar columnas irrelevantes si existen
    drop_cols = [col for col in ['telefono', 'pagina_web', 'descripcion'] if col in df.columns]
    df = df.drop(columns=drop_cols, errors='ignore')

    # Convertir a numérico la columna numero_de_locales (si existe)
    if 'numero_de_locales' in df.columns:
        df['numero_de_locales'] = pd.to_numeric(df['numero_de_locales'], errors='coerce')

    # Eliminar filas vacías
    df = df.dropna(subset=['nombre', 'localidad'], how='any')

    print(f"Datos limpios. Filas finales: {len(df)}, Columnas: {len(df.columns)}")
    return df
