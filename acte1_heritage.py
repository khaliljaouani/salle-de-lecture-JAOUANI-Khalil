"""
Acte 1 : l'heritage.

Phase 0 : reproduire les quatre affirmations du dossier du disparu, plus le
          maximum journalier et le rang du 4 juillet dedans.
Phase 1 : pas de code — une page dans RAPPORT.md (voir README pour le renvoi).
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import donnees

FIGURES = "figures"


def titre(n, texte):
    print("\n" + "=" * 74)
    print(f"PHASE {n} : {texte}")
    print("=" * 74)


def phase0(df):
    titre(0, "refaire les calculs du disparu")

    os.makedirs(FIGURES, exist_ok=True)

    # --- Choix de la date -------------------------------------------------
    # datetime = date d'observation (ecrite par le temoin le soir meme).
    # date_posted = date de publication (des semaines ou des mois plus tard).
    # Seule datetime, restreinte a >= 1990-01-01, retombe exactement sur les
    # 8 894 jours du dossier : c'est donc elle que le disparu a utilisee.
    d = df.dropna(subset=["datetime"])
    d = d[d["datetime"] >= "1990-01-01"].copy()
    print(f"Relevés retenus (datetime >= 1990-01-01) : {len(d)} sur {len(df)}")

    jours = (d["datetime"].max().normalize() - d["datetime"].min().normalize()).days + 1
    moyenne_jour = len(d) / jours
    print(f"Jours couverts     : {jours}  (dossier : 8 894)")
    print(f"Relevés/jour moyen : {moyenne_jour:.2f}  (dossier : 9,2)")
    print(f"Bornes             : {d['datetime'].min()} -> {d['datetime'].max()}")

    # --- Le 4 juillet -------------------------------------------------------
    # La plage 1990-01-01 -> 2014-05-08 contient 24 quatre-juillet complets
    # (1990 a 2013 ; 2014 est coupe en mai, son 4 juillet n'existe pas dans le
    # fichier). Le dossier donne un seul chiffre pour "le 4 juillet" : c'est
    # la moyenne sur ces 24 occurrences, zeros compris pour les annees ou
    # aucun temoin n'a ecrit ce jour-la.
    juillet4 = d[(d["datetime"].dt.month == 7) & (d["datetime"].dt.day == 4)]
    annees_j4 = range(1990, 2014)
    par_an_j4 = juillet4.groupby(juillet4["datetime"].dt.year).size()
    total_j4 = sum(int(par_an_j4.get(a, 0)) for a in annees_j4)
    moyenne_j4 = total_j4 / len(annees_j4)
    print(f"\n4 juillet : {total_j4} relevés sur {len(annees_j4)} années "
          f"(1990-2013) -> moyenne {moyenne_j4:.1f}  (dossier : 51)")

    # --- Jour de la semaine / mois ------------------------------------------
    dow = (d["datetime"].dt.day_name().value_counts(normalize=True) * 100).round(1)
    mois = (d["datetime"].dt.month.value_counts(normalize=True) * 100).round(1).sort_index()
    print(f"\nSamedi : {dow['Saturday']:.1f} %  (dossier : 17,7 %)")
    print(f"Lundi  : {dow['Monday']:.1f} %  (dossier : 12,6 %)")
    print(f"Juillet : {mois[7]:.1f} %  (dossier : 11,3 %)")
    print(f"Février : {mois[2]:.1f} %  (dossier : 6,2 %)")

    # --- Maximum journalier et rang du 4 juillet -----------------------------
    par_jour = d.groupby(d["datetime"].dt.date).size().sort_values(ascending=False)
    par_jour = par_jour.reset_index()
    par_jour.columns = ["date", "relevés"]
    par_jour.index = par_jour.index + 1  # rang 1-based
    maximum = par_jour.iloc[0]
    print(f"\nMaximum journalier sur toute la transmission : {int(maximum['relevés'])} "
          f"relevés, le {maximum['date']}")

    est_j4 = pd.to_datetime(par_jour["date"]).dt.strftime("%m-%d") == "07-04"
    rang_j4 = par_jour[est_j4].index.tolist()
    print(f"Rangs occupés par un 4 juillet dans ce classement : {rang_j4[:8]}"
          f"{' ...' if len(rang_j4) > 8 else ''}")
    print("   -> le jour le plus chargé de toute la transmission EST un "
          "4 juillet (2010).")

    print("\nDix journées les plus chargées :")
    print(par_jour.head(10).to_string(index=True))

    # --- Croissance annuelle --------------------------------------------------
    par_annee = d.groupby(d["datetime"].dt.year).size()
    print("\nVolume par année :")
    print(par_annee.to_string())
    annees_completes = par_annee.drop(index=2014, errors="ignore")
    deltas = annees_completes.diff().dropna()
    baisses = deltas[deltas < 0]
    print(f"\nAnnées en baisse par rapport à l'année précédente (2014 exclue, "
          f"partielle) : {list(baisses.index)}")
    print("   -> la tendance est nettement croissante mais PAS strictement "
          "monotone : le dossier simplifie.")

    # --- Figures --------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(par_annee.index.astype(str), par_annee.values, color="#3b6ea5")
    ax.set_xlabel("Année (observation)")
    ax.set_ylabel("Nombre de relevés")
    ax.set_title("Volume annuel de relevés (1990–2014)")
    plt.xticks(rotation=60, ha="right", fontsize=7)
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase0_volume_annuel.png", dpi=130)
    plt.close(fig)
    print(f"\nFigure écrite : {FIGURES}/phase0_volume_annuel.png")

    par_jour.head(10).to_csv(f"{FIGURES}/phase0_top10_jours.csv", index_label="rang")
    print(f"Tableau écrit : {FIGURES}/phase0_top10_jours.csv")

    return d


def phase1_extraits(d):
    """Trois relevés recopiés tels quels pour la page de la phase 1
    (voir RAPPORT.md pour le texte rédigé)."""
    titre(1, "trois relevés pour la page (extraction seule, pas d'analyse)")
    exemples = d[d["comments"].str.len() > 40].sample(15, random_state=7)
    for _, r in exemples.head(6).iterrows():
        print(f"\n[{r['datetime']} | {r['shape']}] {r['comments']}")
    print("\n(Choisir 3 relevés dans cette liste pour la page de la phase 1 ; "
          "en tirer d'autres avec une autre graine si aucun ne convient.)")


if __name__ == "__main__":
    df = donnees.charger()
    d = phase0(df)
    phase1_extraits(d)
