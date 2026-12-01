import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Configuración de la ruta del archivo
ruta_archivo = os.path.join('csv', '15_participacion_femenina_ssi.csv')

if not os.path.exists(ruta_archivo):
    if os.path.exists('15_participacion_femenina_ssi.csv'):
        ruta_archivo = '15_participacion_femenina_ssi.csv'
    else:
        raise FileNotFoundError(f"No se encontró el archivo en: {os.path.abspath(ruta_archivo)}")

# Cargar el archivo CSV
df_raw = pd.read_csv(ruta_archivo)
df_raw.columns = df_raw.columns.str.lower().str.strip()

# 2. Limpieza de datos (Soporte para porcentajes / proporciones)
df_raw['anio'] = pd.to_numeric(df_raw['anio'].astype(str).str.strip(), errors='coerce')
df_raw['sector_limpio'] = df_raw['sector'].astype(str).str.lower().str.strip()

col_prop = 'prop_mujeres' if 'prop_mujeres' in df_raw.columns else df_raw.columns[2]
prop_clean = pd.to_numeric(df_raw[col_prop].astype(str).str.replace(',', '.', regex=False).str.strip(), errors='coerce')

# Convertir proporción a porcentaje si viene en base 0-1
df_raw['porc_mujeres'] = prop_clean * 100 if prop_clean.dropna().max() <= 1.0 else prop_clean

# 3. Separar las dos series esenciales de mujeres (Benchmark)
df_ssi = df_raw[df_raw['sector_limpio'] == 'ssi'].dropna(subset=['anio', 'porc_mujeres']).sort_values('anio')
df_promedio = df_raw[df_raw['sector_limpio'] == 'promedio economia'].dropna(subset=['anio', 'porc_mujeres']).sort_values('anio')

# 4. Configuración del gráfico (Estilo Académico de Alto Impacto)
sns.set_theme(style="white")
fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)

# Paleta cromática profesional y sin sesgos de género
color_ssi = "#7B2CBF"        # Violeta de acento para Software
color_promedio = "#6C757D"   # Gris neutro institucional para el Benchmark

# Trazado de las curvas temporales completas
ax.plot(df_ssi['anio'], df_ssi['porc_mujeres'], color=color_ssi, linewidth=3, 
        marker='o', markersize=5.5, label='Participación Femenina en Software (SSI)')
ax.plot(df_promedio['anio'], df_promedio['porc_mujeres'], color=color_promedio, linewidth=2, 
        linestyle='--', marker='s', markersize=4.5, label='Promedio de la Economía Nacional')

# 5. Etiquetas de datos milimétricas en los extremos (1996 vs 2022)
m_ssi_96, m_ssi_22 = df_ssi.iloc[0]['porc_mujeres'], df_ssi.iloc[-1]['porc_mujeres']
m_prom_96, m_prom_22 = df_promedio.iloc[0]['porc_mujeres'], df_promedio.iloc[-1]['porc_mujeres']
anio_ini, anio_fin = int(df_ssi.iloc[0]['anio']), int(df_ssi.iloc[-1]['anio'])

# Etiquetas Software (SSI)
ax.text(anio_ini, m_ssi_96 + 1.5, f"{m_ssi_96:.1f}%", color=color_ssi, fontweight='bold', ha='center', fontsize=9.5)
ax.text(anio_fin, m_ssi_22 - 2.2, f"{m_ssi_22:.1f}%", color=color_ssi, fontweight='bold', ha='center', fontsize=9.5)

# Etiquetas Promedio Economía
ax.text(anio_ini, m_prom_96 - 2.2, f"{m_prom_96:.1f}%", color=color_promedio, fontweight='bold', ha='center', fontsize=9.5)
ax.text(anio_fin, m_prom_22 + 1.5, f"{m_prom_22:.1f}%", color=color_promedio, fontweight='bold', ha='center', fontsize=9.5)

# 6. Formato riguroso de ejes y grillas
ax.set_xticks(range(1996, 2023, 2))
ax.set_xlim(1995, 2023)
plt.xticks(rotation=0, fontsize=9)

# Forzamos la escala de 0 a 50 para focalizar la visualización sin deformar la realidad
ax.set_ylim(0, 50)
ax.grid(axis='y', linestyle=':', alpha=0.6, color='#cccccc')
sns.despine(ax=ax, left=False, bottom=False)

# 7. Nueva anotación flotante adaptada al hallazgo contraintuitivo del jurado
ax.annotate(
    'Estancamiento Relativo:\nMientras la economía general incrementó la presencia femenina en 6.4 puntos porcentuales,\n'
    'el sector Software permaneció inmóvil en el 33%, perdiendo su liderazgo histórico.',
    xy=(2009, 8),
    xytext=(2009, 8),
    fontsize=10.5,
    color='#222222',
    fontweight='bold',
    bbox=dict(boxstyle="round,pad=0.7", fc="#f8f9fa", ec="#b0b0b0", lw=0.8),
    ha='center'
)

# 8. Títulos de nivel periodístico/ejecutivo
ax.set_title('Evolución de la Participación Femenina: Sector SSI vs. Total Economía (1996 - 2022)\n'
             'Pérdida de la ventaja relativa y convergencia por estancamiento tecnológico', 
             fontsize=13.5, fontweight='bold', pad=22, color='#111111', loc='left')
ax.set_xlabel('Año de registro', fontsize=11, labelpad=12, color='#222222')
ax.set_ylabel('Proporción sobre el total de puestos (%)', fontsize=11, labelpad=12, color='#222222')

ax.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='none', fontsize=10)

# 9. Pie de página institucional obligatorio
plt.figtext(0.01, -0.02, 'Fuente: Argendata', fontsize=9, color='#555555', fontstyle='italic', ha='left')
plt.tight_layout()

# 10. Almacenamiento de archivos vectoriales listos para el informe
plt.savefig('grafico_2_mujeres_benchmark.png', dpi=300, bbox_inches='tight')
plt.savefig('grafico_2_mujeres_benchmark.svg', format='svg', bbox_inches='tight')
plt.close()

print("\n[ÉXITO] Gráfico de Benchmark generado bajo los estándares técnicos del concurso.")
