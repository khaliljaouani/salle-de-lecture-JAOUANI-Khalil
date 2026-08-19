"""
Acte 3 : le Bureau apprend a relire. L'attention codee a la main (phase 10),
la preuve qu'elle ignore l'ordre puis sa reparation (phase 11), sa facture en
temps (phase 12), deux tetes en parallele (phase 13).

Un seul relevé reel sert de fil rouge a tout l'acte : il contient un pronom
repris deux fois ("it ... it"), condition posee par la phase 10.
"""

import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn as nn

import texte
from modele3 import AttentionUneTete, AttentionMultiTetes, encodage_position_sinusoidal

FIGURES = "figures"
SEED = 42
DIM = 32

RELEVE = "It was cylinder shaped and had lights all around it."


def titre(n, texte_):
    print("\n" + "=" * 74)
    print(f"PHASE {n} : {texte_}")
    print("=" * 74)


def _matrice_figure(mots, poids, titre_fig, chemin):
    fig, ax = plt.subplots(figsize=(6.5, 6))
    im = ax.imshow(poids, cmap="viridis", vmin=0, vmax=poids.max())
    ax.set_xticks(range(len(mots)))
    ax.set_yticks(range(len(mots)))
    ax.set_xticklabels(mots, rotation=60, ha="right", fontsize=9)
    ax.set_yticklabels(mots, fontsize=9)
    ax.set_xlabel("colonne : mot consulté (étiquette)")
    ax.set_ylabel("ligne : mot qui pose la question")
    ax.set_title(titre_fig)
    fig.colorbar(im, ax=ax, shrink=0.8)
    fig.tight_layout()
    fig.savefig(chemin, dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {chemin}")


def phase10():
    titre(10, "chaque mot interroge les autres")
    torch.manual_seed(SEED)

    mots = texte.tokenise(RELEVE)
    print(f"Relevé retenu ({len(mots)} jetons, pronom 'it' repris deux fois) :")
    print(f"   {RELEVE!r}\n   jetons : {mots}")

    vocab = {m: i for i, m in enumerate(sorted(set(mots)))}
    ids = torch.tensor([[vocab[m] for m in mots]])
    embedding = nn.Embedding(len(vocab), DIM)
    x = embedding(ids)                                  # [1, T, DIM]

    tete = AttentionUneTete(DIM)
    sortie, poids = tete(x)
    poids_np = poids[0].detach().numpy()

    sommes = poids_np.sum(axis=1)
    print(f"\nSomme de chaque ligne (doit valoir 1) : "
          f"{[round(float(s), 4) for s in sommes]}")
    print(f"Forme de l'entrée : {tuple(x.shape)}  |  forme de la sortie : "
          f"{tuple(sortie.shape)}  (identiques : {tuple(x.shape) == tuple(sortie.shape)})")

    pos_it = [i for i, m in enumerate(mots) if m == "it"]
    ligne_it = pos_it[-1]                                # le second "it"
    colonne_forte = int(np.argmax(poids_np[ligne_it]))
    print(f"\nLe second 'it' est en position {ligne_it}. Dans sa ligne de la "
          f"matrice, la case la plus forte pointe vers la position "
          f"{colonne_forte} ('{mots[colonne_forte]}'), poids "
          f"{poids_np[ligne_it, colonne_forte]:.4f}.")
    print("   (le modèle n'est pas entraîné : cette valeur peut être quasi "
          "uniforme -- ce qui compte ici, c'est de savoir OÙ regarder, pas "
          "la valeur elle-même.)")

    os.makedirs(FIGURES, exist_ok=True)
    _matrice_figure(mots, poids_np, "Phase 10 : une tête d'attention, non entraînée",
                     f"{FIGURES}/phase10_attention.png")

    return {"mots": mots, "vocab": vocab, "embedding": embedding, "x": x,
            "tete": tete, "poids": poids_np}


def phase11(r10):
    titre(11, "le Conseil mélange vos mots")
    torch.manual_seed(SEED)
    mots, vocab, embedding, tete = r10["mots"], r10["vocab"], r10["embedding"], r10["tete"]

    perm = list(range(len(mots)))
    rng = np.random.RandomState(7)
    rng.shuffle(perm)
    mots_melanges = [mots[i] for i in perm]
    print(f"Ordre original  : {mots}")
    print(f"Ordre mélangé   : {mots_melanges}")

    ids_orig = torch.tensor([[vocab[m] for m in mots]])
    ids_mel = torch.tensor([[vocab[m] for m in mots_melanges]])

    def ecart(sortie_a, sortie_b, perm_b_vers_a):
        # on replace la sortie melangee dans l'ordre original avant de comparer
        remis = torch.zeros_like(sortie_a)
        for pos_dans_melange, pos_originale in enumerate(perm_b_vers_a):
            remis[0, pos_originale] = sortie_b[0, pos_dans_melange]
        return (sortie_a - remis).abs().max().item()

    # --- AVANT correction : pas d'encodage de position -----------------------
    x_orig = embedding(ids_orig)
    x_mel = embedding(ids_mel)
    sortie_orig, poids_orig = tete(x_orig)
    sortie_mel, poids_mel = tete(x_mel)
    ecart_avant = ecart(sortie_orig, sortie_mel, perm)
    print(f"\nAVANT encodage de position : écart phrase correcte / mélangée = "
          f"{ecart_avant:.8f}")

    # --- APRES correction : encodage de position sinusoidal ------------------
    pe = encodage_position_sinusoidal(len(mots), DIM)
    x_orig_pe = embedding(ids_orig) + pe.unsqueeze(0)
    x_mel_pe = embedding(ids_mel) + pe.unsqueeze(0)
    sortie_orig_pe, poids_orig_pe = tete(x_orig_pe)
    sortie_mel_pe, poids_mel_pe = tete(x_mel_pe)
    ecart_apres = ecart(sortie_orig_pe, sortie_mel_pe, perm)
    print(f"APRÈS encodage de position  : écart phrase correcte / mélangée = "
          f"{ecart_apres:.6f}")

    print(f"\nOù l'information manquante a été injectée : dans les VECTEURS "
          f"D'ENTRÉE, avant tout calcul d'attention (x = embedding(mot) + "
          f"position(rang)). Il fallait l'injecter là et pas dans les poids "
          f"eux-mêmes : le mécanisme d'attention (scores/softmax/mélange) "
          f"reste identique à la phase 10, sans savoir qu'il traite "
          f"maintenant des positions -- c'est le vecteur, pas le calcul, qui "
          f"porte le rang du mot.")

    os.makedirs(FIGURES, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))
    for ax, poids, titre_ in [(axes[0], poids_orig[0].detach().numpy(), "Avant (sans position)"),
                               (axes[1], poids_orig_pe[0].detach().numpy(), "Après (avec position)")]:
        im = ax.imshow(poids, cmap="viridis", vmin=0, vmax=poids.max())
        ax.set_xticks(range(len(mots)))
        ax.set_yticks(range(len(mots)))
        ax.set_xticklabels(mots, rotation=60, ha="right", fontsize=8)
        ax.set_yticklabels(mots, fontsize=8)
        ax.set_title(titre_)
    fig.suptitle("Phase 11 : la même phrase, avant / après encodage de position")
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase11_avant_apres.png", dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {FIGURES}/phase11_avant_apres.png")

    return {"ecart_avant": ecart_avant, "ecart_apres": ecart_apres, "pe": pe}


def phase12():
    titre(12, "le Conseil demande la facture")
    torch.manual_seed(SEED)
    tete = AttentionUneTete(DIM)

    longueurs = [32, 64, 128, 256, 512]
    temps, tailles = [], []
    with torch.no_grad():
        for longueur in longueurs:
            x = torch.randn(1, longueur, DIM)
            for _ in range(10):                          # echauffement
                tete(x)
            n_repets = 300
            debut = time.perf_counter()
            for _ in range(n_repets):
                _, poids = tete(x)
            dt = (time.perf_counter() - debut) / n_repets
            temps.append(dt)
            tailles.append(poids.numel())
            print(f"   longueur {longueur:4d} | temps moyen {1000*dt:7.3f} ms | "
                  f"matrice de poids : {longueur}x{longueur} = {poids.numel():>7d} cases")

    print("\nFacteur de temps quand la longueur double :")
    for i in range(1, len(longueurs)):
        facteur_temps = temps[i] / temps[i - 1]
        facteur_cases = tailles[i] / tailles[i - 1]
        print(f"   {longueurs[i-1]:4d} -> {longueurs[i]:4d} : temps x{facteur_temps:.2f} "
              f"(cases x{facteur_cases:.1f}) -- attendu x4 : le calcul est en O(longueur²)")

    os.makedirs(FIGURES, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(longueurs, [1000 * t for t in temps], marker="o")
    ax.set_xlabel("longueur (jetons)")
    ax.set_ylabel("temps d'un passage avant (ms)")
    ax.set_title("Phase 12 : coût de l'attention en fonction de la longueur")
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase12_facture.png", dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {FIGURES}/phase12_facture.png")

    return {"longueurs": longueurs, "temps": temps, "tailles": tailles}


def phase13(r10):
    titre(13, "deux regards sur le même relevé")
    mots, x = r10["mots"], r10["x"]

    torch.manual_seed(SEED)
    multi = AttentionMultiTetes(DIM, n_tetes=2, dim_tete=DIM // 2)
    sortie, poids_liste = multi(x)
    p1, p2 = poids_liste[0][0].detach().numpy(), poids_liste[1][0].detach().numpy()

    def desaccord(a, b):
        return float(np.abs(a - b).mean())              # ecart moyen absolu, case a case

    desaccord_reel = desaccord(p1, p2)

    # Cas de controle : deux tetes qui PARTENT identiques (meme graine, mais
    # une copie explicite des poids pour etre sur qu'elles sont identiques)
    torch.manual_seed(123)
    multi_ctrl = AttentionMultiTetes(DIM, n_tetes=2, dim_tete=DIM // 2)
    multi_ctrl.tetes[1].load_state_dict(multi_ctrl.tetes[0].state_dict())
    _, poids_ctrl = multi_ctrl(x)
    pc1 = poids_ctrl[0][0].detach().numpy()
    pc2 = poids_ctrl[1][0].detach().numpy()
    desaccord_controle = desaccord(pc1, pc2)

    print(f"Désaccord (écart moyen absolu, case à case) entre les deux têtes "
          f"réelles : {desaccord_reel:.4f}")
    print(f"Désaccord du cas de contrôle (deux têtes identiques au départ) : "
          f"{desaccord_controle:.6f}")
    print(f"   -> {desaccord_reel / max(desaccord_controle, 1e-9):.0f}x plus de "
          f"désaccord que le contrôle : les deux têtes regardent bien des "
          f"choses différentes, uniquement parce qu'elles ont démarré "
          f"différemment (aucune des deux n'est entraînée).")

    os.makedirs(FIGURES, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.5))
    for ax, poids, titre_ in [(axes[0], p1, "Tête 1"), (axes[1], p2, "Tête 2")]:
        im = ax.imshow(poids, cmap="viridis", vmin=0, vmax=max(p1.max(), p2.max()))
        ax.set_xticks(range(len(mots)))
        ax.set_yticks(range(len(mots)))
        ax.set_xticklabels(mots, rotation=60, ha="right", fontsize=8)
        ax.set_yticklabels(mots, fontsize=8)
        ax.set_title(titre_)
    fig.suptitle(f"Phase 13 : deux têtes, même relevé (désaccord {desaccord_reel:.3f} "
                 f"vs contrôle {desaccord_controle:.4f})")
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase13_deux_tetes.png", dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {FIGURES}/phase13_deux_tetes.png")

    return {"desaccord_reel": desaccord_reel, "desaccord_controle": desaccord_controle}


if __name__ == "__main__":
    r10 = phase10()
    r11 = phase11(r10)
    r12 = phase12()
    r13 = phase13(r10)
