"""
Genere les 3 graphiques du tableau de bord (dossier dashboard/).
Lancer depuis la racine :  python python/03_charts.py
"""
import pandas as pd, numpy as np, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs("dashboard", exist_ok=True)
BLU, OK, RED, GREY = "#2356C2", "#1E8757", "#C0392B", "#8a97a8"
plt.rcParams.update({"font.size": 11})

cocoa = pd.read_csv("data/cocoa_cameroon.csv")
m = pd.read_csv("data/climate_cocoa_joined.csv")

# 1. Production de cacao 1961-2024 (vue longue)
fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(cocoa.year, cocoa.cocoa_tonnes / 1000, color=OK, lw=2)
ax.set_title("Production de cacao du Cameroun, 1961-2024", fontweight="bold")
ax.set_ylabel("milliers de tonnes")
ax.axvspan(2005, 2023, color=BLU, alpha=.06)
ax.text(2006, cocoa.cocoa_tonnes.max() / 1000 * 0.2,
        "periode etudiee\n(climat disponible)", fontsize=8, color=BLU)
fig.tight_layout(); fig.savefig("dashboard/01_cocoa_production.png", dpi=150); plt.close()

# 2. Pluie vs production : montre l'absence de lien
r = np.corrcoef(m.rain, m.cocoa_tonnes)[0, 1]
fig, ax = plt.subplots(figsize=(8, 5.5))
ax.scatter(m.rain, m.cocoa_tonnes / 1000, color=BLU, s=60)
for _, row in m.iterrows():
    ax.annotate(str(int(row.year)), (row.rain, row.cocoa_tonnes / 1000),
                fontsize=7, color=GREY, xytext=(3, 3), textcoords="offset points")
ax.set_title(f"Pluie annuelle vs production (r = {r:.2f} : pas de lien)", fontweight="bold")
ax.set_xlabel("pluie annuelle regionale (mm)")
ax.set_ylabel("production (milliers de t)")
fig.tight_layout(); fig.savefig("dashboard/02_rain_vs_production.png", dpi=150); plt.close()

# 3. Temperature et production montent ensemble -> tendance commune, pas causalite
fig, ax1 = plt.subplots(figsize=(9, 5))
ax1.plot(m.year, m.temp, color=RED, lw=2, marker="o", ms=3)
ax1.set_ylabel("Temperature moyenne (C)", color=RED)
ax1.tick_params(axis="y", labelcolor=RED)
ax2 = ax1.twinx()
ax2.plot(m.year, m.cocoa_tonnes / 1000, color=OK, lw=2, marker="s", ms=3)
ax2.set_ylabel("Production (milliers de t)", color=OK)
ax2.tick_params(axis="y", labelcolor=OK)
ax1.set_title("Temperature et production montent en parallele\n"
              "(tendance commune - ce n'est pas une cause)", fontweight="bold", fontsize=12)
fig.tight_layout(); fig.savefig("dashboard/03_temp_vs_production.png", dpi=150); plt.close()
print("3 graphiques generes dans dashboard/")
