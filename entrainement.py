"""
Outils d'entrainement partages par les phases 3, 5, 6, 7 de l'acte 2 :
decoupe, vocabulaire, boucle d'entrainement avec courbes train/val, mesure du
temps. Un seul endroit a modifier si la recette change.
"""

import time

import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

import texte

SEED = 42
MAX_LEN = 35  # couvre 100 % des commentaires du jeu retenu (max mesure : 35)


def decouper(d, classes, seed=SEED):
    """Decoupe aleatoire 70/15/15, PAS stratifiee : plusieurs classes n'ont
    que 1 a 8 exemples dans tout le fichier, une stratification echouerait."""
    rng = np.random.RandomState(seed)
    idx = rng.permutation(len(d))
    n = len(d)
    i_tr = idx[: int(0.70 * n)]
    i_val = idx[int(0.70 * n): int(0.85 * n)]
    i_te = idx[int(0.85 * n):]
    idx_classe = {c: i for i, c in enumerate(classes)}
    y = np.array([idx_classe[s] for s in d["shape"]], dtype=np.int64)
    return i_tr, i_val, i_te, y, idx_classe


def preparer_tenseurs(d, y, i_tr, i_val, i_te, longueur=MAX_LEN):
    vocab = texte.Vocabulaire(d["comments"].iloc[i_tr], freq_min=2)
    X = texte.encoder_lot(vocab, d["comments"], longueur)
    Y = torch.tensor(y, dtype=torch.long)
    return vocab, X[i_tr], Y[i_tr], X[i_val], Y[i_val], X[i_te], Y[i_te]


def entrainer(modele, X_tr, y_tr, X_val, y_val, epochs=6, batch_size=128, lr=1e-3,
              weight_decay=0.0, verbose=True):
    optim = torch.optim.Adam(modele.parameters(), lr=lr, weight_decay=weight_decay)
    perte_fn = nn.CrossEntropyLoss()
    lot = DataLoader(TensorDataset(X_tr, y_tr), batch_size=batch_size, shuffle=True)

    pertes_tr, pertes_val, temps = [], [], []
    debut = time.time()
    for ep in range(1, epochs + 1):
        modele.train()
        cumul, n = 0.0, 0
        for xb, yb in lot:
            optim.zero_grad()
            logits = modele(xb)
            perte = perte_fn(logits, yb)
            perte.backward()
            optim.step()
            cumul += perte.item() * len(xb)
            n += len(xb)
        pertes_tr.append(cumul / n)

        modele.eval()
        with torch.no_grad():
            perte_val = perte_fn(modele(X_val), y_val).item()
        pertes_val.append(perte_val)
        temps.append(time.time() - debut)
        if verbose:
            print(f"   époque {ep:2d} | perte train {pertes_tr[-1]:.4f} | "
                  f"perte val {perte_val:.4f} | {temps[-1]:.1f} s écoulées")
    return pertes_tr, pertes_val, temps


def evaluer(modele, X, y, batch_size=512):
    modele.eval()
    preds = []
    with torch.no_grad():
        for i in range(0, len(X), batch_size):
            preds.append(modele(X[i:i + batch_size]).argmax(dim=1))
    preds = torch.cat(preds)
    return (preds == y).float().mean().item(), preds
