import pandas as pd
from pathlib import Path
import datetime 
import numpy as np
#recuperer le dossier ou se trouve le script
BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "data" / "open-meteo-47.22N1.55W15m.csv"
#1: Lire le fichier csv et skprows = 2 pour ignorer les deux premières lignes du fichier
df = pd.read_csv(csv_path,skiprows = 2)
df = df.dropna()
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 200)
# print(df.head())
# convertie la colonne time en datetime
df["time"] = pd.to_datetime(df["time"])
j25 = df[df["time"].dt.date == datetime.date(2026,9,25)]
j29 = df[df["time"].dt.date == datetime.date(2026,9,29)]
print(len(j25))
print(len(j29))
# rayonnement solaire maximum le 25 septembre 2026
print(j25["shortwave_radiation (W/m²)"].max())
# rafales de vent maximum le 29 septembre 2026
print(j29["wind_gusts_10m (m/s)"].max())
