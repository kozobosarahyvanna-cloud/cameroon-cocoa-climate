"""
Telecharge les deux sources de donnees du projet.
  1. NASA POWER (climat) : temperature et pluie mensuelles pour 5 points
     situes dans les regions cacaoyeres du Cameroun, 2005-2023.
  2. Our World in Data / FAO : production annuelle de cacao du Cameroun.

Lancer depuis la racine du depot :  python python/01_fetch_data.py
Les fichiers sont ecrits dans data/.
"""
import requests, pandas as pd, calendar, os

os.makedirs("data", exist_ok=True)

# 5 points representatifs des regions cacaoyeres (lat, lon)
POINTS = {
    "Centre (Mbalmayo)": (3.52, 11.51),
    "Sud (Ebolowa)":     (2.92, 11.15),
    "Sud (Sangmelima)":  (2.94, 11.94),
    "Sud-Ouest (Kumba)": (4.64, 9.45),
    "Littoral (Edea)":   (3.80, 10.12),
}
START, END = 2005, 2023

rows = []
for name, (lat, lon) in POINTS.items():
    url = ("https://power.larc.nasa.gov/api/temporal/monthly/point"
           "?parameters=T2M,PRECTOTCORR&community=ag"
           f"&longitude={lon}&latitude={lat}&start={START}&end={END}&format=JSON")
    data = requests.get(url, timeout=60).json()
    par = data["properties"]["parameter"]
    for ym, t in par["T2M"].items():
        if ym.endswith("13"):          # "13" = moyenne annuelle fournie par l'API, on la saute
            continue
        y, m = int(ym[:4]), int(ym[4:6])
        precip_mm_day = par["PRECTOTCORR"][ym]           # mm/jour
        days = calendar.monthrange(y, m)[1]
        rows.append([name, y, m, t, precip_mm_day, precip_mm_day * days])
    print("ok", name)

clim = pd.DataFrame(rows, columns=["point", "year", "month",
                                   "t2m", "precip_mm_day", "precip_mm_month"])
clim.to_csv("data/nasa_power_monthly.csv", index=False)
print(f"NASA : {len(clim)} lignes mensuelles, {clim.year.nunique()} ans, {clim.point.nunique()} points")

# Production de cacao (OWID / FAO)
c = pd.read_csv("https://ourworldindata.org/grapher/cocoa-bean-production.csv")
c.columns = ["entity", "code", "year", "cocoa_tonnes"]
cmr = c[c.entity == "Cameroon"].copy()
cmr.to_csv("data/cocoa_cameroon.csv", index=False)
print(f"Cacao Cameroun : {cmr.year.min()} -> {cmr.year.max()}, "
      f"derniere valeur {int(cmr.cocoa_tonnes.iloc[-1])} t")
