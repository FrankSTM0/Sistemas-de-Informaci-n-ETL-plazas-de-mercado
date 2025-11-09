# visualize.py
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_visualizations(resumen, promedios):
    """
    Genera gráficos de resumen y los guarda en la carpeta 'graficos'.
    """
    os.makedirs("graficos", exist_ok=True)
    sns.set(style="whitegrid")

    # Gráfico 1: número de plazas por localidad
    plt.figure(figsize=(10, 6))
    sns.barplot(data=resumen, x='localidad', y='cantidad_plazas', color='skyblue')
    plt.title("Número de Plazas por Localidad")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig("graficos/plazas_por_localidad.png")
    plt.close()

    # Gráfico 2: promedio de locales por plaza
    if not promedios.empty:
        plt.figure(figsize=(10, 6))
        sns.barplot(data=promedios, x='localidad', y='promedio_locales', color='salmon')
        plt.title("Promedio de Locales por Plaza")
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.savefig("graficos/promedio_locales.png")
        plt.close()

    # Gráfico 3: distribución de plazas (pie chart)
    plt.figure(figsize=(8, 8))
    plt.pie(resumen['cantidad_plazas'], labels=resumen['localidad'], autopct='%1.1f%%', startangle=90)
    plt.title("Distribución de Plazas por Localidad")
    plt.tight_layout()
    plt.savefig("graficos/distribucion_plazas.png")
    plt.close()

    print("Gráficos creados correctamente.")
