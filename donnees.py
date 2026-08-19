"""
Chargement et reparation de la transmission Klaxo-3.

Reprend telle quelle la logique etablie dans la partie 1 (bureau-analyse-terrestre/analyse.py) :
meme URL, meme reparation des 196 lignes a 12 champs, meme typage des colonnes.
Ce module est importe par tous les actes ; il ne fait rien tout seul.
"""

import csv
import os
import urllib.request

import numpy as np
import pandas as pd

URL = ("https://raw.githubusercontent.com/planetsig/ufo-reports/master/"
       "csv-data/ufo-complete-geocoded-time-standardized.csv")
FICHIER = "releves_klaxo3.csv"
COLONNES = ["datetime", "city", "state", "country", "shape", "duration_seconds",
            "duration_hours_min", "comments", "date_posted", "latitude", "longitude"]
REMAP = [0, 1, 2, 3, 6, 5, 7, 8, 9, 10, 11]  # reparation des 196 lignes a 12 champs


def telecharger():
    if not os.path.exists(FICHIER):
        print("Telechargement de la transmission ...")
        urllib.request.urlretrieve(URL, FICHIER)
    print(f"Transmission locale : {FICHIER} "
          f"({os.path.getsize(FICHIER) / 1024 / 1024:.1f} Mo)")


def charger():
    """Retourne le DataFrame complet, types corrects, pret pour les actes."""
    telecharger()

    lignes_completes, lignes_a_part = [], []
    with open(FICHIER, encoding="utf-8", errors="replace", newline="") as f:
        for champs in csv.reader(f):
            (lignes_completes if len(champs) == 11 else lignes_a_part).append(champs)
    for champs in lignes_a_part:
        if len(champs) == 12:
            lignes_completes.append([champs[i] for i in REMAP])

    df = pd.DataFrame(lignes_completes, columns=COLONNES)

    for col in ["latitude", "longitude"]:
        df[col] = pd.to_numeric(df[col].replace("", np.nan), errors="coerce")
    df["duration_seconds"] = pd.to_numeric(
        df["duration_seconds"].replace("", np.nan).astype(str)
        .str.replace("`", "", regex=False), errors="coerce")

    brut = df["datetime"].replace("", np.nan)
    conv = pd.to_datetime(brut, format="%m/%d/%Y %H:%M", errors="coerce")
    rattrape = pd.to_datetime(
        brut.where(conv.isna()).str.replace(" 24:00", " 00:00", regex=False),
        format="%m/%d/%Y %H:%M", errors="coerce") + pd.Timedelta(days=1)
    df["datetime"] = conv.fillna(rattrape)
    df["date_posted"] = pd.to_datetime(df["date_posted"].replace("", np.nan),
                                        format="%m/%d/%Y", errors="coerce")

    df["shape"] = df["shape"].str.strip().str.lower().replace("", np.nan)
    df["comments"] = df["comments"].fillna("")

    print(f"Relevés en mémoire : {len(df)}")
    return df


if __name__ == "__main__":
    d = charger()
    print(d.dtypes)
    print(d.head(3))
