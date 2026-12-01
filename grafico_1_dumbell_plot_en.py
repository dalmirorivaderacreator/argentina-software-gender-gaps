import os
import duckdb
import matplotlib.pyplot as plt

# Datos: capa Gold del proyecto dbt (ejecutar antes `dbt build` en dbt_brecha_ssi/).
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
    gap = dict(con.execute(
        "select year, ssi_gender_pay_gap * 100 from marts.fct_ssi_vs_economia_anual "
        "where year in (1996, 2022)"
    ).fetchall())

# Configuración de estilo general (limpio y minimalista - Anti-Chartjunk)
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.edgecolor'] = '#CCCCCC'
plt.rcParams['axes.linewidth'] = 0.8

# ---------------------------------------------------------
# PANEL UNICO: Dumbbell Plot (Evolución de la Brecha Salarial)
# ---------------------------------------------------------
fig1, ax1 = plt.subplots(figsize=(8, 2.8), dpi=300)

y_pos = 0
x_1996 = round(gap[1996], 1)
x_2022 = round(gap[2022], 1)
reduction_pp = round(x_1996 - x_2022)

# 1. Línea conector central de la mancuerna
ax1.plot([x_2022, x_1996], [y_pos, y_pos], color='#CCCCCC', linewidth=3, zorder=1)

# 2. Flecha direccional para guiar la lectura de la reducción (de 1996 a 2022)
ax1.annotate('', xy=(x_2022 + 2.5, y_pos), xytext=(x_1996 - 2.5, y_pos),
             arrowprops=dict(arrowstyle="->", color='#555555', lw=1.8), zorder=2)

# 3. Puntos extremos de datos
ax1.scatter(x_1996, y_pos, color='#D95F02', s=180, zorder=3)
ax1.scatter(x_2022, y_pos, color='#D95F02', s=180, zorder=3)

# 4. Etiquetas directas de datos sobre los puntos
ax1.text(x_1996, y_pos + 0.15, f'1996\n{x_1996:.1f}%', ha='center', va='bottom', fontweight='bold', color='#D95F02', fontsize=10)
ax1.text(x_2022, y_pos + 0.15, f'2022\n{x_2022:.1f}%', ha='center', va='bottom', fontweight='bold', color='#D95F02', fontsize=10)

# 5. Texto explicativo del hallazgo analítico central
ax1.text(30, y_pos - 0.22, f'{reduction_pp} percentage-point reduction\nin the earnings gap',
         ha='center', va='top', fontstyle='italic', color='#444444', fontsize=9.5)

# 6. Limpieza absoluta de ejes y chartjunk (quitar ticks y bordes)
ax1.set_xlim(10, 50)
ax1.set_ylim(-0.55, 0.5)
ax1.set_xlabel('Gender Pay Gap (%)', fontsize=9.5, color='#333333', labelpad=8)
ax1.get_yaxis().set_visible(False)
ax1.tick_params(axis='x', colors='#666666', length=0)  # Elimina marquitas físicas del eje X
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_visible(False)

# 7. Exportación y guardado en alta fidelidad y formato vectorial
plt.tight_layout()

# Guarda el SVG solicitado para el maquetado sin pérdida de resolución
plt.savefig('Graficos/panel1_dotplot_en.svg', format='svg', bbox_inches='tight')

# Guarda también un PNG de respaldo para vista previa rápida en Windows
plt.savefig('Graficos/panel1_dotplot_en.png', format='png', bbox_inches='tight', dpi=300)

plt.close()

print("[ÉXITO] Se aisló el Dumbbell Plot correctamente.")
print("-> Guardado archivo vectorial: 'Graficos/panel1_dotplot_en.svg'")
print("-> Guardado archivo de imagen: 'Graficos/panel1_dotplot_en.png'")
