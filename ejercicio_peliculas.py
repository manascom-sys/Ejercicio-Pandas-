import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("peliculas.csv")

df_transformado = df[["titulo", "genero", "calificacion"]].copy()

df_transformado["clasica"] = df["anio"] < 1995


def clasificar_apreciacion(calificacion):
    if calificacion > 8.5:
        return "Excelente"
    elif 7.0 <= calificacion <= 8.5:
        return "Buena"
    elif 5.0 <= calificacion < 7.0:
        return "Regular"
    elif 3.0 <= calificacion < 5.0:
        return "Mala"
    elif 0.0 <= calificacion < 3.0:
        return "Pésima"
    return "Sin clasificar"


df_transformado["apreciacion"] = df_transformado["calificacion"].apply(
    clasificar_apreciacion
)

df_transformado.to_csv("peliculas_transformadas.csv", index=False, encoding="utf-8")

promedio_por_genero = (
    df.groupby("genero")["calificacion"].mean().sort_values(ascending=False)
)
cantidad_por_genero = (
    df.groupby("genero")["titulo"].count().sort_values(ascending=False)
)


plt.figure(figsize=(10, 6))
ax1 = promedio_por_genero.plot(kind="bar", color="#a98bb4", edgecolor="#422d4a")
ax1.set_facecolor("#dacddf")
plt.gcf().patch.set_facecolor("#e6dee9")
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.xticks(rotation=45, ha="right")
plt.ylim(0, 10)
plt.grid(axis="y", linestyle="--", alpha=0.5)
for i, valor in enumerate(promedio_por_genero):
    ax1.text(i, valor + 0.15, f"{valor:.2f}", ha="center", va="bottom", fontsize=9)
plt.tight_layout()
plt.savefig("generosCalificaciones.png", dpi=150)
plt.close()


plt.figure(figsize=(10, 6))
ax2 = cantidad_por_genero.plot(kind="bar", color="#af427b", edgecolor="#531736")
ax2.set_facecolor("#edd5e1")
plt.gcf().patch.set_facecolor("#f6eaf0")
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)
for i, valor in enumerate(cantidad_por_genero):
    ax2.text(i, valor + 0.5, str(valor), ha="center", va="bottom", fontsize=9)
plt.tight_layout()
plt.savefig("generosCantidad.png", dpi=150)
plt.close()