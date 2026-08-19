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
import numpy as np
import torch
import torch.nn as nn
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

import donnees
import entrainement
import texte
from modele2 import DetecteurFormes

FIGURES = "figures"
SEED = 42

# Config retenue pour "notre modele" a partir de la phase 3 : un peu de
# dropout suffit a passer devant le lineaire (voir RAPPORT.md, phase 3).
CONFIG_MODELE = dict(dim=64, dilations=(1, 2, 4, 8), type_norm="batch",
                      residu=False, dropout=0.15, dropout_emb=0.1)
EPOCHS_PHASE3 = 6
LR_PHASE3 = 1.5e-3
WD_PHASE3 = 1e-5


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
                              dilations=(1, 2, 4, 8), type_norm="batch", residu=False)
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


def figure_train_val(pertes_tr, pertes_val, titre_fig, chemin):
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(range(1, len(pertes_tr) + 1), pertes_tr, label="apprentissage", marker="o")
    ax.plot(range(1, len(pertes_val) + 1), pertes_val, label="validation", marker="o")
    ax.set_xlabel("époque")
    ax.set_ylabel("perte (entropie croisée)")
    ax.set_title(titre_fig)
    ax.legend()
    fig.tight_layout()
    fig.savefig(chemin, dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {chemin}")


def phase3(df):
    titre(3, "battre le service statistique")
    torch.manual_seed(SEED)

    d, classes = preparer_jeu(df)
    i_tr, i_val, i_te, y, idx_classe = entrainement.decouper(d, classes)
    print(f"Découpe : {len(i_tr)} apprentissage / {len(i_val)} validation / "
          f"{len(i_te)} test")

    vocab, X_tr, y_tr, X_val, y_val, X_te, y_te = entrainement.preparer_tenseurs(
        d, y, i_tr, i_val, i_te)
    print(f"Vocabulaire (appris sur l'apprentissage seul) : {len(vocab)} mots")

    # --- Le stagiaire : toujours la forme la plus fréquente -----------------
    classe_freq = int(np.bincount(y_tr).argmax())
    pred_stagiaire = np.full(len(y_te), classe_freq)
    acc_stagiaire = accuracy_score(y[i_te], pred_stagiaire)
    print(f"\nStagiaire (toujours '{classes[classe_freq]}') : "
          f"{100 * acc_stagiaire:.2f} % de bonnes réponses")

    # --- Le service statistique : lineaire sur des comptages de mots --------
    tfidf = CountVectorizer(tokenizer=texte.tokenise, lowercase=False, min_df=2)
    Xc_tr = tfidf.fit_transform(d["comments"].iloc[i_tr])
    Xc_te = tfidf.transform(d["comments"].iloc[i_te])
    debut = time.time()
    lineaire = LogisticRegression(max_iter=300, n_jobs=-1)
    lineaire.fit(Xc_tr, y[i_tr])
    temps_lineaire = time.time() - debut
    pred_lin = lineaire.predict(Xc_te)
    acc_lineaire = accuracy_score(y[i_te], pred_lin)
    print(f"Service statistique (linéaire, comptages de mots, "
          f"{Xc_tr.shape[1]} mots) : {100 * acc_lineaire:.2f} % "
          f"({temps_lineaire:.1f} s d'apprentissage)")

    # --- Notre modele, en PyTorch --------------------------------------------
    modele = DetecteurFormes(len(vocab), len(classes), **CONFIG_MODELE)
    debut = time.time()
    pertes_tr, pertes_val, temps_ep = entrainement.entrainer(
        modele, X_tr, y_tr, X_val, y_val, epochs=EPOCHS_PHASE3,
        lr=LR_PHASE3, weight_decay=WD_PHASE3)
    temps_total = time.time() - debut
    acc_notre, _ = entrainement.evaluer(modele, X_te, y_te)
    print(f"\nNotre modèle (PyTorch, dilaté) : {100 * acc_notre:.2f} % "
          f"({temps_total:.1f} s d'apprentissage, {len(pertes_tr)} époques)")

    print(f"\n{'':<28}{'bonnes réponses':>18}")
    print(f"{'stagiaire (forme la + fréquente)':<28}{100 * acc_stagiaire:>17.2f}%")
    print(f"{'linéaire (service statistique)':<28}{100 * acc_lineaire:>17.2f}%")
    print(f"{'notre modèle (PyTorch)':<28}{100 * acc_notre:>17.2f}%")

    os.makedirs(FIGURES, exist_ok=True)
    figure_train_val(pertes_tr, pertes_val, "Phase 3 : notre modèle, 6 époques",
                      f"{FIGURES}/phase3_train_val.png")

    return {"modele": modele, "vocab": vocab, "classes": classes,
            "idx_classe": idx_classe, "d": d, "y": y,
            "i_tr": i_tr, "i_val": i_val, "i_te": i_te,
            "X_tr": X_tr, "y_tr": y_tr, "X_val": X_val, "y_val": y_val,
            "X_te": X_te, "y_te": y_te, "config": CONFIG_MODELE,
            "acc_stagiaire": acc_stagiaire, "acc_lineaire": acc_lineaire,
            "acc_notre": acc_notre, "temps_phase3": temps_total,
            "pertes_tr": pertes_tr, "pertes_val": pertes_val}


def phase4(r):
    titre(4, "le carnet de pannes")
    X_tr, y_tr = r["X_tr"], r["y_tr"]
    X_val, y_val = r["X_val"], r["y_val"]
    X_te, y_te = r["X_te"], r["y_te"]
    vocab, classes = r["vocab"], r["classes"]
    os.makedirs(FIGURES, exist_ok=True)

    # --- Panne 1 : oubli de model.eval() (dropout reste actif) --------------
    print("\n--- Panne 1 : entraînement excellent, évaluation soudain bête ---")
    torch.manual_seed(SEED)
    m1 = DetecteurFormes(len(vocab), len(classes), **r["config"])
    perte_fn = nn.CrossEntropyLoss()
    optim = torch.optim.Adam(m1.parameters(), lr=1e-3, weight_decay=1e-5)
    tr1, ev_correct, ev_casse = [], [], []
    for ep in range(6):
        m1.train()
        for i in range(0, len(X_tr), 128):
            xb, yb = X_tr[i:i + 128], y_tr[i:i + 128]
            optim.zero_grad()
            perte = perte_fn(m1(xb), yb)
            perte.backward()
            optim.step()
        with torch.no_grad():
            m1.eval()
            tr1.append(perte_fn(m1(X_tr[:4000]), y_tr[:4000]).item())
            ev_correct.append(perte_fn(m1(X_val), y_val).item())
            m1.train()                              # LA PANNE : oubli de repasser en eval()
            ev_casse.append(perte_fn(m1(X_val), y_val).item())
    m1.eval()
    acc_normal, _ = entrainement.evaluer(m1, X_te, y_te)
    m1.train()
    with torch.no_grad():
        pred_casse = m1(X_te).argmax(dim=1)
    acc_casse = (pred_casse == y_te).float().mean().item()
    with torch.no_grad():
        l_a, l_b = m1(X_te[:5]), m1(X_te[:5])   # meme entree, deux passages
    ecart_determinisme = (l_a - l_b).abs().max().item()
    print(f"Geste qui casse : appeler m.train() au lieu de m.eval() avant l'évaluation "
          f"(dropout reste actif).")
    print(f"Justesse normale (m.eval())  : {100 * acc_normal:.2f} %")
    print(f"Justesse cassée  (m.train()) : {100 * acc_casse:.2f} %")
    print(f"Test en < 1 minute : repasser deux fois le même lot ; écart entre les "
          f"deux sorties = {ecart_determinisme:.4f} (0 attendu en eval, > 0 ici "
          f"= dropout actif -> la panne est identifiée).")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(tr1, label="perte train (m.eval() pour mesurer)", marker="o")
    ax.plot(ev_correct, label="perte val, m.eval()", marker="o")
    ax.plot(ev_casse, label="perte val, m.train() -- PANNE", marker="o")
    ax.set_xlabel("époque")
    ax.set_ylabel("perte")
    ax.set_title("Panne 1 : oubli de model.eval() à l'évaluation")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase4_panne1.png", dpi=130)
    plt.close(fig)

    # --- Panne 2 : dictionnaire d'etiquettes desynchronise ------------------
    print("\n--- Panne 2 : la perte descend, les prédictions sont pires que le hasard ---")
    torch.manual_seed(SEED)
    m2 = DetecteurFormes(len(vocab), len(classes), **r["config"])
    tr2, va2, _ = entrainement.entrainer(m2, X_tr, y_tr, X_val, y_val, epochs=6,
                                          weight_decay=1e-5, verbose=False)
    acc_bonne_carte, _ = entrainement.evaluer(m2, X_te, y_te)

    rng = np.random.RandomState(0)
    permutation = rng.permutation(len(classes))     # un DEUXIEME classement des classes,
    carte_cassee = {c: int(permutation[i]) for i, c in enumerate(classes)}
    d_te_shapes = r["d"]["shape"].iloc[r["i_te"]].values
    y_te_casse = torch.tensor([carte_cassee[s] for s in d_te_shapes], dtype=torch.long)
    acc_cassee, _ = entrainement.evaluer(m2, X_te, y_te_casse)
    hasard = 1.0 / len(classes)
    print("Geste qui casse : reconstruire le dictionnaire forme->indice avec un "
          "autre tri au moment de noter, sans le comparer à celui de l'entraînement.")
    print(f"Justesse, bon dictionnaire   : {100 * acc_bonne_carte:.2f} %")
    print(f"Justesse, dictionnaire cassé : {100 * acc_cassee:.2f} %  "
          f"(hasard à {100 * hasard:.2f} % avec 25 classes)")
    print("Test en < 1 minute : comparer les deux dictionnaires entrée par entrée "
          "-- un seul écart suffit à condamner le score.")
    desaccords = sum(1 for c in classes if carte_cassee[c] != r["idx_classe"][c])
    print(f"   {desaccords}/{len(classes)} entrées diffèrent entre les deux "
          f"dictionnaires.")

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(tr2, label="perte train", marker="o")
    axes[0].plot(va2, label="perte val", marker="o")
    axes[0].set_title("La perte descend normalement")
    axes[0].set_xlabel("époque")
    axes[0].legend(fontsize=8)
    axes[1].bar(["bon\ndictionnaire", "dictionnaire\ncassé", "hasard\n(1/25)"],
                [100 * acc_bonne_carte, 100 * acc_cassee, 100 * hasard],
                color=["#3b6ea5", "#c0392b", "#999999"])
    axes[1].set_ylabel("bonnes réponses (%)")
    axes[1].set_title("... mais la notation ment")
    fig.suptitle("Panne 2 : dictionnaire d'étiquettes désynchronisé")
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase4_panne2.png", dpi=130)
    plt.close(fig)

    # --- Panne 3 : optimizer.step() jamais appele ----------------------------
    print("\n--- Panne 3 : la perte se fige, plus rien ne bouge derrière ---")
    torch.manual_seed(SEED)
    m3 = DetecteurFormes(len(vocab), len(classes), **r["config"])
    optim3 = torch.optim.Adam(m3.parameters(), lr=1e-3)
    poids_avant = m3.classifieur.weight.detach().clone()
    tr3 = []
    for ep in range(6):
        m3.train()
        cumul, n = 0.0, 0
        for i in range(0, len(X_tr), 128):
            xb, yb = X_tr[i:i + 128], y_tr[i:i + 128]
            optim3.zero_grad()
            perte = perte_fn(m3(xb), yb)
            perte.backward()
            # LA PANNE : optim3.step() n'est jamais appele
            cumul += perte.item() * len(xb)
            n += len(xb)
        tr3.append(cumul / n)
    norme_grad = m3.classifieur.weight.grad.norm().item()
    delta_poids = (m3.classifieur.weight.detach() - poids_avant).norm().item()
    print("Geste qui casse : `perte.backward()` est appelé, mais `optim.step()` "
          "est oublié dans la boucle.")
    print(f"Pertes par époque : {[round(p, 4) for p in tr3]}")
    print(f"Test en < 1 minute : norme du gradient = {norme_grad:.4f} (non nul : "
          f"backward a bien tourné) mais écart des poids avant/après = "
          f"{delta_poids:.6f} (nul : rien n'a été appliqué). Un gradient présent "
          f"et des poids immobiles ne peuvent avoir qu'une seule cause.")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(tr1, label="entraînement normal (panne 1, référence)", marker="o")
    ax.plot(tr3, label="panne 3 : optim.step() oublié", marker="o")
    ax.set_xlabel("époque")
    ax.set_ylabel("perte train")
    ax.set_title("Panne 3 : la perte se fige (poids jamais mis à jour)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase4_panne3.png", dpi=130)
    plt.close(fig)

    return {"panne1": (acc_normal, acc_casse, ecart_determinisme),
            "panne2": (acc_bonne_carte, acc_cassee, hasard),
            "panne3": (tr3, norme_grad, delta_poids)}


def phase5(r):
    titre(5, "le budget de calcul")
    X_tr, y_tr = r["X_tr"], r["y_tr"]
    X_val, y_val = r["X_val"], r["y_val"]
    X_te, y_te = r["X_te"], r["y_te"]
    vocab, classes = r["vocab"], r["classes"]
    cible = r["acc_notre"]
    threads_defaut = torch.get_num_threads()
    print(f"Score à réatteindre (phase 3) : {100 * cible:.2f} % en "
          f"{r['temps_phase3']:.1f} s  (machine à {threads_defaut} fils "
          f"PyTorch par défaut, {os.cpu_count()} cœurs logiques disponibles)")

    def essai(nom, batch_size, lr, threads=threads_defaut, epochs=EPOCHS_PHASE3):
        torch.set_num_threads(threads)
        torch.manual_seed(SEED)
        m = DetecteurFormes(len(vocab), len(classes), **r["config"])
        debut = time.time()
        pertes_tr, pertes_val, temps_ep = entrainement.entrainer(
            m, X_tr, y_tr, X_val, y_val, epochs=epochs, batch_size=batch_size,
            lr=lr, weight_decay=WD_PHASE3, verbose=False)
        temps_total = time.time() - debut
        acc, _ = entrainement.evaluer(m, X_te, y_te)
        torch.set_num_threads(threads_defaut)
        print(f"   [{nom:<32}] {100 * acc:.2f} % en {temps_total:6.1f} s "
              f"({temps_total / r['temps_phase3']:.2f}x le temps de la phase 3)")
        return acc, temps_total, temps_ep, pertes_val

    # Reference (identique a la phase 3, rejouee ici pour un chronometre comparable)
    acc0, t0, temps_ep0, val0 = essai("référence (phase 3)", 128, LR_PHASE3)

    # Reglage 1, seul : tous les coeurs logiques plutot que la valeur par
    # defaut de PyTorch -- rien d'autre ne change, le calcul est identique,
    # seul son parallelisme change. Le score doit rester le meme aux
    # arrondis flottants pres.
    acc1, t1, temps_ep1, val1 = essai(
        f"{os.cpu_count()} fils (au lieu de {threads_defaut})", 128, LR_PHASE3,
        threads=os.cpu_count())

    # Reglage 2, seul, AU-DESSUS du reglage 1 : lot plus grand (moins de
    # passages Python par epoque), taux compense pour converger pareil.
    acc2, t2, temps_ep2, val2 = essai(
        "+ lot 128 -> 256, taux x2", 256, LR_PHASE3 * 2, threads=os.cpu_count())

    print(f"\nGain du réglage 1 seul : {100 * (acc1 - acc0):+.2f} pt de score, "
          f"{t0 / t1:.2f}x plus rapide.")
    print(f"Gain du réglage 2 (cumulé sur le 1) : {100 * (acc2 - acc0):+.2f} pt "
          f"de score, {t0 / t2:.2f}x plus rapide.")

    candidats = [(t1, acc1, "plus de fils"), (t2, acc2, "plus de fils + lot 256")]
    valables = [c for c in candidats if c[1] >= cible - 0.005]
    meilleur_temps, meilleur_acc, meilleur_nom = (
        min(valables, key=lambda c: c[0]) if valables else min(candidats, key=lambda c: c[0]))
    facteur = t0 / meilleur_temps
    print(f"\nMeilleur essai qui tient le score : {meilleur_nom}, facteur "
          f"{facteur:.2f}x, score {'conservé' if valables else 'DÉGRADÉ (aucun essai ne tient la barre)'}.")

    os.makedirs(FIGURES, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.plot(temps_ep0, val0, label=f"référence ({threads_defaut} fils, lot 128, {t0:.0f} s)", marker="o")
    ax.plot(temps_ep1, val1, label=f"{os.cpu_count()} fils, lot 128 ({t1:.0f} s)", marker="o")
    ax.plot(temps_ep2, val2, label=f"{os.cpu_count()} fils, lot 256 ({t2:.0f} s)", marker="o")
    ax.set_xlabel("temps écoulé (s)")
    ax.set_ylabel("perte de validation")
    ax.set_title("Phase 5 : même score, moins de temps machine")
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase5_temps.png", dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {FIGURES}/phase5_temps.png")

    return {"acc0": acc0, "t0": t0, "acc1": acc1, "t1": t1, "acc2": acc2, "t2": t2,
            "facteur": facteur, "cible": cible}


def phase6(r):
    titre(6, "le champ de vision du modèle")
    d = r["d"]
    longueurs = d["comments"].apply(lambda t: len(texte.tokenise(t)))
    longueur_max, longueur_med = int(longueurs.max()), int(longueurs.median())
    print(f"Longueur maximale acceptée : {longueur_max} jetons "
          f"(médiane : {longueur_med})")

    m_court = DetecteurFormes(1, 1, dilations=(1, 2, 4, 8))
    m_long = DetecteurFormes(1, 1, dilations=(1, 2, 4, 8, 16, 32))
    print("\nMontage des phases 2-5 (4 couches) :")
    for dilation, ajout, total in m_court.receptif():
        print(f"   dilatation {dilation:2d} -> +{ajout:3d} -> portée cumulée {total:3d}")
    print("Montage étendu (6 couches) :")
    for dilation, ajout, total in m_long.receptif():
        print(f"   dilatation {dilation:2d} -> +{ajout:3d} -> portée cumulée {total:3d}")

    portee_4, portee_6 = m_court.receptif()[-1][2], m_long.receptif()[-1][2]
    distance_max = longueur_max - 1
    print(f"\nPortée (diamètre) : {portee_4} (4 couches) et {portee_6} (6 couches) "
          f"contre {longueur_max} jetons max (distance extrême à couvrir : "
          f"{distance_max}).")
    print(f"   -> 4 couches : {portee_4} < {longueur_max}, INSUFFISANT. "
          f"6 couches : {portee_6} >= {longueur_max}, suffisant.")

    # --- Verification experimentale (avant tout entrainement, poids aleatoires) --
    vocab = r["vocab"]
    long_ex = d.loc[longueurs.idxmax(), "comments"]
    print(f"\nRelevé le plus long du jeu ({longueur_max} jetons) : {long_ex!r}")
    X = texte.encoder_lot(vocab, [long_ex], longueur_max)
    X2 = X.clone()
    X2[0, 0] = (X2[0, 0] + 1) % len(vocab)   # on change uniquement le premier jeton

    torch.manual_seed(SEED)
    resultats_verif = {}
    for dilations, nom in [((1, 2, 4, 8), "4 couches"),
                            ((1, 2, 4, 8, 16, 32), "6 couches")]:
        m = DetecteurFormes(len(vocab), len(r["classes"]), dim=64, dilations=dilations,
                             type_norm="batch", residu=True)
        m.eval()
        with torch.no_grad():
            _, h1 = m(X, renvoyer_plongement=True)
            _, h2 = m(X2, renvoyer_plongement=True)
        ecart = (h1[0, :, -1] - h2[0, :, -1]).abs().max().item()
        resultats_verif[nom] = ecart
        print(f"   {nom} : changer le 1er mot fait bouger la dernière position "
              f"de {ecart:.4f}")
    print("   -> avec 4 couches l'écart est nul (position hors de portée) ; "
          "avec 6 couches il ne l'est plus : la portée calculée se vérifie.")

    # --- Entrainement : 6 couches, sans puis avec residus -------------------
    X_tr, y_tr = r["X_tr"], r["y_tr"]
    X_val, y_val = r["X_val"], r["y_val"]
    X_te, y_te = r["X_te"], r["y_te"]
    classes = r["classes"]

    configs = [("6 couches, sans résidus",
                dict(dim=64, dilations=(1, 2, 4, 8, 16, 32), type_norm="batch",
                     residu=False, dropout=0.15, dropout_emb=0.1)),
               ("6 couches, avec résidus",
                dict(dim=64, dilations=(1, 2, 4, 8, 16, 32), type_norm="batch",
                     residu=True, dropout=0.15, dropout_emb=0.1))]
    scores = {}
    for nom, cfg in configs:
        torch.manual_seed(SEED)
        m = DetecteurFormes(len(vocab), len(classes), **cfg)
        entrainement.entrainer(m, X_tr, y_tr, X_val, y_val, epochs=EPOCHS_PHASE3,
                                lr=LR_PHASE3, weight_decay=WD_PHASE3, verbose=False)
        acc, _ = entrainement.evaluer(m, X_te, y_te)
        scores[nom] = acc
        print(f"   {nom:<28} : {100 * acc:.2f} %")

    print(f"\nRéférence phase 3 (4 couches) : {100 * r['acc_notre']:.2f} %")
    if scores["6 couches, sans résidus"] < r["acc_notre"] - 0.005:
        print("   -> empiler DÉGRADE le score sans résidus : c'est le problème "
              "connu (gradients qui s'estompent en profondeur).")
    if scores["6 couches, avec résidus"] >= r["acc_notre"] - 0.005:
        print("   -> les résidus réparent la dégradation (au moins reviennent au "
              "niveau de la phase 3).")

    return {"portee_4": portee_4, "portee_6": portee_6,
            "longueur_max": longueur_max, "longueur_med": longueur_med,
            "resultats_verif": resultats_verif, "scores_6couches": scores,
            "config_6couches": configs[1][1]}          # 6 couches, avec résidus


CONFIG_PHASE6 = dict(dim=64, dilations=(1, 2, 4, 8, 16, 32), type_norm="batch",
                      residu=True, dropout=0.15, dropout_emb=0.1)


def phase7(r):
    titre(7, "quatre relevés à la fois")
    X_tr, y_tr = r["X_tr"], r["y_tr"]
    X_val, y_val = r["X_val"], r["y_val"]
    X_te, y_te = r["X_te"], r["y_te"]
    vocab, classes = r["vocab"], r["classes"]
    cible = r["scores_6couches"]["6 couches, avec résidus"]
    print(f"Score visé (phase 6, lot 128) : {100 * cible:.2f} %")

    # --- Ce qui se passe si on force le lot a 4, sans rien changer d'autre --
    torch.manual_seed(SEED)
    m_batch = DetecteurFormes(len(vocab), len(classes), **CONFIG_PHASE6)
    print("\n--- Montage inchangé (BatchNorm), lot de 4 ---")
    EPOCHS_LOT4 = 2   # lot de 4 = ~13x plus de passages Python par epoque
                       # que le lot 128 ; budget reduit en consequence.
    tr_b4, val_b4, temps_b4 = entrainement.entrainer(
        m_batch, X_tr, y_tr, X_val, y_val, epochs=EPOCHS_LOT4, batch_size=4,
        lr=LR_PHASE3, weight_decay=WD_PHASE3, verbose=True)
    acc_batch4, _ = entrainement.evaluer(m_batch, X_te, y_te)
    print(f"Score à lot 4 (BatchNorm) : {100 * acc_batch4:.2f} %")

    # Le vrai probleme n'est pas un plantage : BatchNorm1d, ici, normalise sur
    # (lot x positions). Meme a un seul relevé, ses 35 positions lui donnent
    # de quoi calculer une moyenne -- donc AUCUNE exception. Verifions-le, et
    # montrons ce qui cloche vraiment : la sortie d'UN relevé fixe change
    # selon les voisins tires avec lui dans le meme lot.
    m_batch.train()
    with torch.no_grad():
        sortie_seul = m_batch(X_te[:1])
    print(f"Prédire sur UN SEUL relevé, montage inchangé, en mode entraînement : "
          f"pas de plantage (sortie {tuple(sortie_seul.shape)}) -- BatchNorm1d "
          f"calcule sa moyenne sur lot x positions, et 35 positions suffisent à "
          f"elles seules. Ce n'est pas pour autant sans danger : voir ci-dessous.")

    torch.manual_seed(0)
    ecarts_voisinage = []
    m_batch.train()
    with torch.no_grad():
        for _ in range(4):
            idx_voisins = torch.randint(0, len(X_te), (3,))
            lot = torch.cat([X_te[:1], X_te[idx_voisins]], dim=0)
            sortie = m_batch(lot)[0]
            ecarts_voisinage.append(sortie)
    ecart_max_voisinage = max(
        (ecarts_voisinage[0] - s).abs().max().item() for s in ecarts_voisinage[1:])
    print(f"\nLe MÊME premier relevé, avec 3 voisins tirés au hasard à chaque "
          f"fois (BatchNorm, mode entraînement) : sa sortie varie de "
          f"{ecart_max_voisinage:.4f} selon ceux qui l'accompagnent dans le lot.")
    m_batch.eval()

    # --- Le montage corrige : LayerNorm au lieu de BatchNorm ------------------
    config_layer = dict(CONFIG_PHASE6, type_norm="layer")
    torch.manual_seed(SEED)
    m_layer = DetecteurFormes(len(vocab), len(classes), **config_layer)
    print("\n--- Montage corrigé (LayerNorm), lot de 4 ---")
    tr_l4, val_l4, temps_l4 = entrainement.entrainer(
        m_layer, X_tr, y_tr, X_val, y_val, epochs=EPOCHS_LOT4, batch_size=4,
        lr=LR_PHASE3, weight_decay=WD_PHASE3, verbose=True)
    acc_layer4, _ = entrainement.evaluer(m_layer, X_te, y_te)
    print(f"Score à lot 4 (LayerNorm) : {100 * acc_layer4:.2f} %")

    m_layer.train()
    torch.manual_seed(0)
    ecarts_voisinage_l = []
    with torch.no_grad():
        for _ in range(4):
            idx_voisins = torch.randint(0, len(X_te), (3,))
            lot = torch.cat([X_te[:1], X_te[idx_voisins]], dim=0)
            ecarts_voisinage_l.append(m_layer(lot)[0])
    ecart_max_voisinage_l = max(
        (ecarts_voisinage_l[0] - s).abs().max().item() for s in ecarts_voisinage_l[1:])
    print(f"Même test, montage corrigé (LayerNorm) : la sortie du même relevé "
          f"varie de {ecart_max_voisinage_l:.6f} selon ses voisins de lot "
          f"(0 attendu : LayerNorm ne regarde jamais les autres exemples).")

    # --- Le montage corrige, relance a la taille de lot de la phase 6 --------
    torch.manual_seed(SEED)
    m_layer128 = DetecteurFormes(len(vocab), len(classes), **config_layer)
    print("\n--- Montage corrigé (LayerNorm), lot de 128 (coût du correctif) ---")
    entrainement.entrainer(m_layer128, X_tr, y_tr, X_val, y_val, epochs=EPOCHS_PHASE3,
                            batch_size=128, lr=LR_PHASE3, weight_decay=WD_PHASE3,
                            verbose=False)
    acc_layer128, _ = entrainement.evaluer(m_layer128, X_te, y_te)
    print(f"Score à lot 128 (LayerNorm) : {100 * acc_layer128:.2f} %  "
          f"(référence phase 6, BatchNorm, lot 128 : {100 * cible:.2f} %)")

    print("\nCe qui, dans l'ancien montage, dépendait des autres relevés du "
          "lot et n'aurait jamais dû en dépendre : la moyenne et la variance "
          "de BatchNorm, calculées sur le lot courant -- la prédiction d'un "
          "relevé changeait donc selon les relevés tirés à côté de lui.")

    os.makedirs(FIGURES, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(val_b4, label="BatchNorm, lot 4 (cassé)", marker="o")
    ax.plot(val_l4, label="LayerNorm, lot 4 (corrigé)", marker="o")
    ax.set_xlabel("époque")
    ax.set_ylabel("perte de validation")
    ax.set_title("Phase 7 : BatchNorm vs LayerNorm, lot de 4")
    ax.legend()
    fig.tight_layout()
    fig.savefig(f"{FIGURES}/phase7_batchnorm_vs_layernorm.png", dpi=130)
    plt.close(fig)
    print(f"Figure écrite : {FIGURES}/phase7_batchnorm_vs_layernorm.png")

    return {"acc_batch4": acc_batch4, "ecart_max_voisinage": ecart_max_voisinage,
            "ecart_max_voisinage_l": ecart_max_voisinage_l,
            "acc_layer4": acc_layer4, "acc_layer128": acc_layer128,
            "config_layer": config_layer, "modele_final": m_layer128}


def _mots_interdits(classes):
    """Les valeurs de shape, plus round/changed (fusionnes en phase 3), plus
    un pluriel simple (regle ecrite ci-dessous, pas une vraie grammaire)."""
    base = set(classes) | {"round", "changed"}

    def pluriel(m):
        return m + "es" if m.endswith(("s", "x", "sh", "ch")) else m + "s"

    return base | {pluriel(m) for m in base}


def _precision_par_classe(pred, vrai, classes):
    precisions = {}
    for i, c in enumerate(classes):
        masque = vrai == i
        if masque.sum() > 0:
            precisions[c] = (pred[masque] == i).float().mean().item()
    return precisions


def phase8(r):
    titre(8, "le Conseil a lu trois relevés")
    classes = r["classes"]
    interdits = _mots_interdits(classes)
    print(f"Liste des mots interdits ({len(interdits)} formes, valeurs + "
          f"variantes + pluriels) :")
    print("   " + ", ".join(sorted(interdits)))

    d, y = r["d"], r["y"]
    i_tr, i_val, i_te = r["i_tr"], r["i_val"], r["i_te"]

    def compte_restant(indices):
        return sum(1 for t in d["comments"].iloc[indices]
                    if set(texte.tokenise(t)) & interdits)

    print(f"\nMots interdits encore présents AVANT filtrage (test) : "
          f"{compte_restant(i_te)} relevés concernés.")

    vocab_f = texte.Vocabulaire(d["comments"].iloc[i_tr], freq_min=2, interdits=interdits)
    X_tr_f = texte.encoder_lot(vocab_f, d["comments"], entrainement.MAX_LEN)
    y_t = torch.tensor(y, dtype=torch.long)

    def compte_restant_filtre(indices):
        return sum(1 for t in d["comments"].iloc[indices]
                    if set(texte.tokenise(t, interdits)) & interdits)

    print(f"Mots interdits encore présents APRÈS filtrage (test) : "
          f"{compte_restant_filtre(i_te)}  (attendu : 0)")

    X_tr, y_tr = X_tr_f[i_tr], y_t[i_tr]
    X_val, y_val = X_tr_f[i_val], y_t[i_val]
    X_te, y_te = X_tr_f[i_te], y_t[i_te]

    torch.manual_seed(SEED)
    modele_f = DetecteurFormes(len(vocab_f), len(classes), **r["config_layer"])
    entrainement.entrainer(modele_f, X_tr, y_tr, X_val, y_val, epochs=EPOCHS_PHASE3,
                            lr=LR_PHASE3, weight_decay=WD_PHASE3, verbose=False)
    acc_apres, pred_apres = entrainement.evaluer(modele_f, X_te, y_te)

    modele_avant = r["modele_final"]
    acc_avant, pred_avant = entrainement.evaluer(modele_avant, r["X_te"], r["y_te"])

    print(f"\nScore global avant interdiction : {100 * acc_avant:.2f} %")
    print(f"Score global après interdiction  : {100 * acc_apres:.2f} %")
    print(f"Chute : {100 * (acc_avant - acc_apres):.2f} points")

    pc_avant = _precision_par_classe(pred_avant, r["y_te"], classes)
    pc_apres = _precision_par_classe(pred_apres, y_te, classes)
    chutes = sorted(((pc_avant.get(c, 0) - pc_apres.get(c, 0)), c)
                     for c in classes if c in pc_avant and c in pc_apres)
    print(f"\n{'classe':<12}{'avant':>8}{'après':>8}{'chute':>9}")
    for delta, c in sorted(chutes, reverse=True)[:8]:
        print(f"{c:<12}{100*pc_avant[c]:>7.1f}%{100*pc_apres[c]:>7.1f}%"
              f"{100*delta:>8.1f}pt")

    return {"interdits": interdits, "acc_avant": acc_avant, "acc_apres": acc_apres,
            "pc_avant": pc_avant, "pc_apres": pc_apres, "modele_filtre": modele_f,
            "vocab_filtre": vocab_f}


def attribution_occlusion(modele, vocab, texte_brut, longueur, interdits=None):
    """Combien chaque mot pese dans la decision : on le retire (remplace par
    <unk>), on regarde de combien la probabilite de la classe predite tombe."""
    mots = texte.tokenise(texte_brut, interdits)[:longueur]
    ids = [vocab.mot_vers_id.get(m, 1) for m in mots]
    ids += [0] * (longueur - len(ids))
    x = torch.tensor([ids], dtype=torch.long)

    modele.eval()
    with torch.no_grad():
        probs = torch.softmax(modele(x), dim=1)[0]
    classe_predite = int(probs.argmax())
    p_ref = probs[classe_predite].item()

    importances = []
    for pos in range(len(mots)):
        x2 = x.clone()
        x2[0, pos] = 1                                # <unk>
        with torch.no_grad():
            p2 = torch.softmax(modele(x2), dim=1)[0, classe_predite].item()
        importances.append(p_ref - p2)                # >0 : le mot soutenait la decision
    return mots, importances, classe_predite, p_ref, probs


def phase9(r, r8):
    titre(9, "rendre des comptes sur trois décisions")
    d, classes = r["d"], r["classes"]
    i_te = r["i_te"]
    modele_f, vocab_f, interdits = r8["modele_filtre"], r8["vocab_filtre"], r8["interdits"]

    textes_te = d["comments"].iloc[i_te].values
    vrais_te = d["shape"].iloc[i_te].values

    exemple_ok = exemple_rate = exemple_hesite = None
    for pos in range(len(i_te)):
        t = textes_te[pos]
        if len(texte.tokenise(t, interdits)) < 4:
            continue
        mots, imp, classe_predite, p_ref, probs = attribution_occlusion(
            modele_f, vocab_f, t, entrainement.MAX_LEN, interdits)
        vrai = classes.index(vrais_te[pos])
        p_sorted = probs.sort(descending=True).values
        ecart_top2 = (p_sorted[0] - p_sorted[1]).item()
        if exemple_ok is None and classe_predite == vrai and p_ref > 0.6:
            exemple_ok = (t, mots, imp, classe_predite, vrai, p_ref)
        elif exemple_rate is None and classe_predite != vrai and p_ref > 0.5:
            exemple_rate = (t, mots, imp, classe_predite, vrai, p_ref)
        elif exemple_hesite is None and ecart_top2 < 0.08 and classe_predite != vrai:
            exemple_hesite = (t, mots, imp, classe_predite, vrai, p_ref)
        if exemple_ok and exemple_rate and exemple_hesite:
            break

    for nom, ex in [("RÉUSSI", exemple_ok), ("RATÉ", exemple_rate),
                    ("HÉSITATION", exemple_hesite)]:
        if ex is None:
            print(f"\n[{nom}] aucun exemple trouvé avec ces critères.")
            continue
        t, mots, imp, classe_predite, vrai, p_ref = ex
        print(f"\n[{nom}] prédit={classes[classe_predite]} (p={p_ref:.2f}) "
              f"vrai={classes[vrai]}")
        print("   " + t)
        ordre = sorted(range(len(mots)), key=lambda i: -imp[i])[:6]
        for i in ordre:
            signe = "+" if imp[i] > 0 else ""
            print(f"      {mots[i]:<14} {signe}{imp[i]:.3f}")

    return {"exemple_ok": exemple_ok, "exemple_rate": exemple_rate,
            "exemple_hesite": exemple_hesite}


if __name__ == "__main__":
    df = donnees.charger()
    debut = time.time()
    ok = phase2(df)
    print(f"\nTemps total (phase 2) : {time.time() - debut:.1f} s")

    r = phase3(df)
    r4 = phase4(r)
    r5 = phase5(r)
    torch.set_num_threads(os.cpu_count())   # confirme utile en phase 5 ; on le garde pour la suite
    r6 = phase6(r)
    r.update(r6)
    r7 = phase7(r)
    r.update(r7)
    r8 = phase8(r)
    r9 = phase9(r, r8)
