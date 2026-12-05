import pandas as pd
import matplotlib.pyplot as plt
import re

ARCHIVO_ENTRADA = "datos_crudos.txt"
ARCHIVO_SALIDA_CSV = "vuelo_cohete_limpio.csv"

filas_limpias = []

# 1. Leer y limpiar el archivo de texto crudo
with open(ARCHIVO_ENTRADA, "r", encoding="utf-8", errors="ignore") as f:
    for linea in f:
        # Si la línea tiene el formato del Monitor Serial ("05:19:15.292 -> datos"), nos quedamos solo con lo de la derecha
        if "->" in linea:
            linea = linea.split("->")[1]
        
        linea = linea.strip()
        
        # Filtramos únicamente las líneas que empiezan con un número (el tiempo_ms) y tienen 7 columnas
        partes = linea.split(",")
        if len(partes) == 7:
            try:
                valores = [float(x) for x in partes]
                filas_limpias.append(valores)
            except ValueError:
                # Ignora encabezados como "tiempo_ms,ax_cohete..." o textos del menú
                continue

if not filas_limpias:
    print("No se encontraron datos válidos en el archivo. Revisa el formato.")
    exit()

# 2. Crear tabla estructurada (DataFrame)
columnas = ["tiempo_ms", "ax", "ay", "az", "gx", "gy", "gz"]
df = pd.DataFrame(filas_limpias, columns=columnas)

# Crear columna de tiempo relativo en segundos (empezando desde 0.00 s)
df["tiempo_s"] = (df["tiempo_ms"] - df["tiempo_ms"].iloc[0]) / 1000.0

# Calcular aceleración total resultante (magnitud 3D)
df["accel_total"] = (df["ax"]**2 + df["ay"]**2 + df["az"]**2)**0.5

# Reordenar columnas para que sea más cómodo de leer
df = df[["tiempo_s", "tiempo_ms", "ax", "ay", "az", "accel_total", "gx", "gy", "gz"]]

# 3. Exportar a un CSV limpio listo para abrir en Excel
df.to_csv(ARCHIVO_SALIDA_CSV, index=False)

# 4. Imprimir resumen en consola
print("\n" + "="*50)
print(f"RESUMEN DEL VUELO ({len(df)} muestras procesadas)")
print("="*50)
print(f"Duración total:      {df['tiempo_s'].max():.2f} segundos")
print(f"Aceleración Z máx:   {df['az'].max():.3f} m/s²")
print(f"Aceleración Z mín:   {df['az'].min():.3f} m/s²")
print(f"Giro máximo (X/Y/Z): {df[['gx', 'gy', 'gz']].abs().max().max():.2f} °/s")
print(f"\nArchivo limpio guardado como: '{ARCHIVO_SALIDA_CSV}'")
print("\nPrimeras 5 filas procesadas:")
print(df.head().to_string(index=False))

# 5. Graficar Aceleración y Giroscopio
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
fig.suptitle("Telemetría del Cohete (MPU6050 Calibrado)", fontsize=14, fontweight="bold")

# Gráfica 1: Aceleración
ax1.plot(df["tiempo_s"], df["ax"], label="Ax (Lateral)", alpha=0.8)
ax1.plot(df["tiempo_s"], df["ay"], label="Ay (Lateral)", alpha=0.8)
ax1.plot(df["tiempo_s"], df["az"], label="Az (Vertical / Nariz)", linewidth=2, color="red")
ax1.axhline(-9.81, color="gray", linestyle="--", linewidth=0.9, label="Gravedad (-9.81 m/s²)")
ax1.set_ylabel("Aceleración (m/s²)")
ax1.grid(True, linestyle=":", alpha=0.6)
ax1.legend(loc="upper right")

# Gráfica 2: Velocidad Angular (Giroscopio)
ax2.plot(df["tiempo_s"], df["gx"], label="Gx (Pitch/Roll)", alpha=0.85)
ax2.plot(df["tiempo_s"], df["gy"], label="Gy (Pitch/Roll)", alpha=0.85)
ax2.plot(df["tiempo_s"], df["gz"], label="Gz (Giro sobre eje / Yaw)", alpha=0.85)
ax2.set_xlabel("Tiempo (segundos)")
ax2.set_ylabel("Velocidad Angular (°/s)")
ax2.grid(True, linestyle=":", alpha=0.6)
ax2.legend(loc="upper right")

plt.tight_layout()
plt.show()