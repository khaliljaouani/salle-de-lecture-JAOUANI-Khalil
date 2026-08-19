"""
Acte 2 : le detecteur de formes.

Tache unique : comments entre, une forme sort.
Phase 2 : test d'acceptation (8 relevés, appris par coeur).
"""

import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import torch
import torch.nn as nn

import donnees
import texte
from modele2 import DetecteurFormes

FIGURES = "figures"
SEED = 42


def titre(n, texte_):
    print("\n" + "=" * 74)
    print(f"PHASE {n} : {texte_}")
    print("=" * 74)


def preparer_jeu(df):
    """Les trois decisions de la phase 3, appliquees ici pour que tout
    l'acte 2 travaille sur le meme jeu et les memes classes."""
    d = df.dropna(subset=["shape"]).copy()
    n_trous = len(df) - len(d)
    d["shape"] = d["shape"].replace({"round": "circle", "changed": "changing"})
    avant = len(d)
    d = d[~d["shape"].isin(["unknown", "other"])]
    n_fourretout = avant - len(d)
    d = d.reset_index(drop=True)
    classes = sorted(d["shape"].unique())
    print(f"Relevés sans forme retirés : {n_trous}")
    print(f"Relevés unknown/other retirés : {n_fourretout}")
    print(f"Relevés retenus : {len(d)}  |  classes retenues : {len(classes)}")
    return d, classes


def phase2(df):
    titre(2, "le test d'acceptation du Bureau")
    torch.manual_seed(SEED)

    d, _ = preparer_jeu(df)
    huit = d[d["comments"].str.len() > 20].sample(8, random_state=SEED).reset_index(drop=True)
    print("\nLes 8 relevés du test :")
    for _, r in huit.iterrows():
        print(f"   [{r['shape']:<10}] {r['comments'][:70]}")

    classes = sorted(huit["shape"].unique())
    print(f"\n{len(classes)} classes distinctes parmi les 8.")
    idx_classe = {c: i for i, c in enumerate(classes)}
    y = torch.tensor([idx_classe[s] for s in huit["shape"]], dtype=torch.long)

    vocab = texte.Vocabulaire(huit["comments"], freq_min=1)
    longueur = max(len(texte.tokenise(t)) for t in huit["comments"])
    X = texte.encoder_lot(vocab, huit["comments"], longueur)
    print(f"Vocabulaire (sur ces 8 textes) : {len(vocab)} mots. Longueur fixée : {longueur}.")

    modele = DetecteurFormes(len(vocab), len(classes), dim=64,
                              dilations=(1, 2, 4, 8), type_norm="layer", residu=True)
    optim = torch.optim.Adam(modele.parameters(), lr=3e-3)
    perte_fn = nn.CrossEntropyLoss()

    pertes = []
    max_iter = 2000
    for it in range(1, max_iter + 1):
        modele.train()
        optim.zero_grad()
        logits = modele(X)
        perte = perte_fn(logits, y)
        perte.backward()
        optim.step()
        pertes.append(perte.item())
        if it % 100 == 0 or it == 1:
            pred = logits.argmax(dim=1)
            justes = int((pred == y).sum())
            print(f"   itération {it:4d} | perte {perte.item():.4f} | {justes}/8 justes")
        if perte.item() < 1e-4:
            pred = logits.argmax(dim=1)
            if int((pred == y).sum()) == 8:
                break

    modele.eval()
    with torch.no_grad():
        logits = modele(X)
    pred = logits.argmax(dim=1)
    justes = int((pred == y).sum())

    print(f"\nItérations nécessaires : {len(pertes)}")
    print("Prédictions finales vs vraies formes :")
    for i in range(8):
        print(f"   prédit={classes[pred[i]]:<10} vrai={classes[y[i]]:<10} "
              f"{'OK' if pred[i] == y[i] else 'FAUX'}")
    print(f"\n{justes}/8 justes.")
    if justes < 8:
        print("ÉCHEC : le montage n'a pas passé le test d'acceptation.")

    os.makedirs(FIGURES, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(pertes)
    ax.set_xlabel("itération")
    ax.set_ylabel("perte (entropie croisée)")
    ax.set_title(f"Phase 2 : mémorisation de 8 relevés ({len(pertes)} itérations)")
    ax.set_yscale("log")
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase2_courbe_perte.png", dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {FIGURES}/phase2_courbe_perte.png")

    return justes == 8


if __name__ == "__main__":
    df = donnees.charger()
    debut = time.time()
    ok = phase2(df)
    print(f"\nTemps total : {time.time() - debut:.1f} s")
