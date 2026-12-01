import os
import duckdb
import matplotlib.pyplot as plt
import seaborn as sns

# 1-3. Datos: capa Gold del proyecto dbt (ejecutar antes `dbt build` en dbt_brecha_ssi/).
# El tipado, la limpieza y la normalización de sectores ya están hechos y testeados en dbt.
# Este script está declarado como exposure en dbt_brecha_ssi/models/marts/exposures.yml
# Rutas relativas a la raíz del repo: dbt crea la base en la carpeta desde donde se ejecuta
# (dbt_brecha_ssi/ si se sigue el README, o la raíz si se usa --project-dir).
REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
CANDIDATES = [os.environ.get('GOLD_DUCKDB_PATH'),
              os.path.join(REPO_ROOT, 'dbt_brecha_ssi', 'contar_con_datos.duckdb'),
              os.path.join(REPO_ROOT, 'contar_con_datos.duckdb')]
DB_PATH = next((p for p in CANDIDATES if p and os.path.exists(p)), None)
if DB_PATH is None:
    raise FileNotFoundError("Gold database not found. Run `dbt build --profiles-dir .` "
                            "inside dbt_brecha_ssi/ first (or set GOLD_DUCKDB_PATH).")

with duckdb.connect(DB_PATH, read_only=True) as con:
    df_gold = con.execute(
        "select year as anio, sector_code, female_share * 100 as porc_mujeres "
        "from marts.fct_brecha_y_participacion_ssi order by year"
    ).df()

df_ssi = df_gold[df_gold['sector_code'] == 'SSI']
df_promedio = df_gold[df_gold['sector_code'] == 'ECONOMY_AVG']

# 4. Configuración del gráfico (Estilo Académico de Alto Impacto)
sns.set_theme(style="white")
fig, ax = plt.subplots(figsize=(11.5, 6.5), dpi=300)

# Paleta cromática profesional y sin sesgos de género
color_ssi = "#7B2CBF"        # Violeta de acento para Software
color_promedio = "#6C757D"   # Gris neutro institucional para el Benchmark

# Trazado de las curvas temporales completas
ax.plot(df_ssi['anio'], df_ssi['porc_mujeres'], color=color_ssi, linewidth=3, 
        marker='o', markersize=5.5, label='Female Participation in Software (SSI)')
ax.plot(df_promedio['anio'], df_promedio['porc_mujeres'], color=color_promedio, linewidth=2, 
        linestyle='--', marker='s', markersize=4.5, label='National Economy Average')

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
    'Relative Stagnation:\nWhile the overall economy increased female presence by '
    f'{m_prom_22 - m_prom_96:.1f} percentage points,\n'
    'the Software sector stayed flat at 33%, losing its historical lead.',
    xy=(2009, 8),
    xytext=(2009, 8),
    fontsize=10.5,
    color='#222222',
    fontweight='bold',
    bbox=dict(boxstyle="round,pad=0.7", fc="#f8f9fa", ec="#b0b0b0", lw=0.8),
    ha='center'
)

# 8. Títulos de nivel periodístico/ejecutivo
ax.set_title('Evolution of Female Participation: SSI Sector vs. Total Economy (1996 - 2022)\n'
             'Loss of relative advantage and convergence through stagnation in tech',
             fontsize=13.5, fontweight='bold', pad=22, color='#111111', loc='left')
ax.set_xlabel('Year', fontsize=11, labelpad=12, color='#222222')
ax.set_ylabel('Share of total jobs (%)', fontsize=11, labelpad=12, color='#222222')

ax.legend(loc='upper left', frameon=True, facecolor='white', edgecolor='none', fontsize=10)

# 9. Pie de página institucional obligatorio
plt.figtext(0.01, -0.02, 'Source: Argendata', fontsize=9, color='#555555', fontstyle='italic', ha='left')
plt.tight_layout()

# 10. Almacenamiento de archivos vectoriales listos para el informe
plt.savefig('Graficos/grafico_2_mujeres_benchmark_en.png', dpi=300, bbox_inches='tight')
plt.savefig('Graficos/grafico_2_mujeres_benchmark_en.svg', format='svg', bbox_inches='tight')
plt.close()

print("\n[ÉXITO] Gráfico de Benchmark generado bajo los estándares técnicos del concurso.")
