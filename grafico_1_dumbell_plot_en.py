import matplotlib.pyplot as plt

# Configuración de estilo general (limpio y minimalista - Anti-Chartjunk)
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.edgecolor'] = '#CCCCCC'
plt.rcParams['axes.linewidth'] = 0.8

# ---------------------------------------------------------
# PANEL UNICO: Dumbbell Plot (Evolución de la Brecha Salarial)
# ---------------------------------------------------------
fig1, ax1 = plt.subplots(figsize=(8, 2.8), dpi=300)

y_pos = 0
x_1996 = 39.9
x_2022 = 19.9

# 1. Línea conector central de la mancuerna
ax1.plot([x_2022, x_1996], [y_pos, y_pos], color='#CCCCCC', linewidth=3, zorder=1)

# 2. Flecha direccional para guiar la lectura de la reducción (de 1996 a 2022)
ax1.annotate('', xy=(x_2022 + 2.5, y_pos), xytext=(x_1996 - 2.5, y_pos),
             arrowprops=dict(arrowstyle="->", color='#555555', lw=1.8), zorder=2)

# 3. Puntos extremos de datos
ax1.scatter(x_1996, y_pos, color='#D95F02', s=180, zorder=3)
ax1.scatter(x_2022, y_pos, color='#D95F02', s=180, zorder=3)

# 4. Etiquetas directas de datos sobre los puntos
ax1.text(x_1996, y_pos + 0.15, '1996\n39.9%', ha='center', va='bottom', fontweight='bold', color='#D95F02', fontsize=10)
ax1.text(x_2022, y_pos + 0.15, '2022\n19.9%', ha='center', va='bottom', fontweight='bold', color='#D95F02', fontsize=10)

# 5. Texto explicativo del hallazgo analítico central
ax1.text(30, y_pos - 0.22, '20 percentage-point reduction\nin the earnings gap', 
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
