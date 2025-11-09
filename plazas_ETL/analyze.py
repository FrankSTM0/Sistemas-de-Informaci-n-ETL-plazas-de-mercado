# analyze.py
import pandas as pd
import os

def analyze_data(df, output_dir):
    """
    Agrupa y genera estadísticas sobre las plazas por localidad.
    """
    # Contar plazas por localidad
    resumen = df.groupby('localidad').size().reset_index(name='cantidad_plazas')

    # Promedio de locales por plaza
    if 'numero_de_locales' in df.columns:
        promedios = df.groupby('localidad')['numero_de_locales'].mean().reset_index()
        promedios.rename(columns={'numero_de_locales': 'promedio_locales'}, inplace=True)
    else:
        promedios = pd.DataFrame(columns=['localidad', 'promedio_locales'])

    # Guardar resultados
    os.makedirs(output_dir, exist_ok=True)
    resumen.to_csv(os.path.join(output_dir, 'resumen_plazas.csv'), index=False)
    promedios.to_csv(os.path.join(output_dir, 'promedios_locales.csv'), index=False)

    print("Archivos resumen generados correctamente.")
    return resumen, promedios
