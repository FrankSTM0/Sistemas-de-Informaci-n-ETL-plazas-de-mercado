# main.py
import argparse
from extract import load_data
from transform import clean_data
from analyze import analyze_data
from visualize import create_visualizations
import os

def main():
    parser = argparse.ArgumentParser(description="ETL de Plazas de Mercado en Bogotá")
    parser.add_argument("--input", "-i", default="plazas-de-mercado.csv", help="Ruta del archivo CSV de entrada")
    parser.add_argument("--out", "-o", default="data", help="Directorio de salida")
    args = parser.parse_args()

    input_path = args.input
    output_dir = args.out

    # Crear carpetas si no existen
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs("graficos", exist_ok=True)

    print(f"\n[1] Extrayendo datos desde: {input_path}")
    df = load_data(input_path)
    if df is None:
        print("Error al cargar el archivo. Revisa el formato o la ruta.")
        return

    print("[2] Transformando datos...")
    df_clean = clean_data(df)

    print("[3] Analizando información...")
    resumen, promedios = analyze_data(df_clean, output_dir)

    print("[4] Generando visualizaciones...")
    create_visualizations(resumen, promedios)

    print("\nProceso ETL completado con éxito.")
    print(f"Archivos guardados en: {output_dir}/ y graficos/")

if __name__ == "__main__":
    main()