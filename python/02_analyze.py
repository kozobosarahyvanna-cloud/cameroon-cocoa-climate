"""
Croise le climat et la production, puis mesure s'il y a un lien.

Etapes :
  - climat mensuel -> climat annuel par point (temp = moyenne, pluie = somme)
  - moyenne regionale par annee
  - jointure avec la production de cacao sur l'annee
  - correlations de Pearson (meme annee, et climat de t vs recolte de t+1)
  - comparaison des annees seches vs les autres

Lancer depuis la racine :  python python/02_analyze.py
Ecrit data/climate_cocoa_joined.csv
"""
import pandas as pd, numpy as np

clim = pd.read_csv("data/nasa_power_monthly.csv")
cocoa = pd.read_csv("data/cocoa_cameroon.csv")

# climat annuel : d'abord par point-annee, puis moyenne entre les points
py = clim.groupby(["point", "year"]).agg(temp=("t2m", "mean"),
                                         rain=("precip_mm_month", "sum")).reset_index()
nat = py.groupby("year").agg(temp=("temp", "mean"), rain=("rain", "mean")).reset_index()
nat["temp"] = nat.temp.round(2)
nat["rain"] = nat.rain.round(0)
print("=== Climat annuel regional (zones cacao) ===")
print(nat.to_string(index=False))

# jointure avec la production
m = nat.merge(cocoa[["year", "cocoa_tonnes"]], on="year", how="inner").sort_values("year")
print(f"\n=== Jointure climat x production ({len(m)} ans) ===")
print(m.assign(cocoa_t=m.cocoa_tonnes.astype(int))[["year", "temp", "rain", "cocoa_t"]]
      .to_string(index=False))

def pear(a, b):
    return round(np.corrcoef(a, b)[0, 1], 3)

print("\n=== Correlations (meme annee) ===")
print("pluie vs production :", pear(m.rain, m.cocoa_tonnes))
print("temp  vs production :", pear(m.temp, m.cocoa_tonnes))

# decalage d'un an : le climat de l'annee t influence-t-il la recolte de t+1 ?
m2 = nat.copy()
m2["year_next"] = m2.year + 1
lag = m2.merge(cocoa[["year", "cocoa_tonnes"]],
               left_on="year_next", right_on="year", how="inner")
print("\n=== Correlations decalees (climat t -> recolte t+1) ===")
print("pluie(t) vs prod(t+1):", pear(lag.rain, lag.cocoa_tonnes))
print("temp(t)  vs prod(t+1):", pear(lag.temp, lag.cocoa_tonnes))

# annees seches vs les autres
dry_thr = m.rain.quantile(0.25)
dry = m[m.rain <= dry_thr]
print("\n=== Annees les plus seches (quart inferieur de pluie) ===")
print(dry.assign(cocoa_t=m.cocoa_tonnes.astype(int))[["year", "rain", "cocoa_t"]]
      .to_string(index=False))
print("prod. moyenne annees seches :", int(dry.cocoa_tonnes.mean()),
      "t | autres annees :", int(m[m.rain > dry_thr].cocoa_tonnes.mean()), "t")

m.to_csv("data/climate_cocoa_joined.csv", index=False)
print("\nsauvegarde data/climate_cocoa_joined.csv")
