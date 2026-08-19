"""
Acte 3 : l'attention, ecrite a la main. Rien que des tenseurs, des produits
matriciels, un softmax, des couches lineaires -- rien qui porte deja le mot
"attention", aucune bibliotheque de modeles preentraines.
"""

import torch
import torch.nn as nn


class AttentionUneTete(nn.Module):
    """Trois couches lineaires (question, etiquette, contenu), puis le calcul
    du tableau, mot pour mot :
        scores = questions @ etiquettes.T / sqrt(dimension)
        poids  = softmax(scores)
        sortie = poids @ contenus
    Aucun ordre n'entre dans ce calcul : voir modele3.EncodagePosition.
    """

    def __init__(self, dim, dim_tete=None):
        super().__init__()
        self.dim_tete = dim_tete or dim
        self.vers_question = nn.Linear(dim, self.dim_tete, bias=False)
        self.vers_etiquette = nn.Linear(dim, self.dim_tete, bias=False)
        self.vers_contenu = nn.Linear(dim, self.dim_tete, bias=False)

    def forward(self, x, masque=None):
        # x : [B, T, dim]
        questions = self.vers_question(x)
        etiquettes = self.vers_etiquette(x)
        contenus = self.vers_contenu(x)

        scores = questions @ etiquettes.transpose(-2, -1) / (self.dim_tete ** 0.5)
        if masque is not None:
            scores = scores.masked_fill(~masque.unsqueeze(1), float("-inf"))
        poids = torch.softmax(scores, dim=-1)
        sortie = poids @ contenus
        return sortie, poids


class AttentionMultiTetes(nn.Module):
    """Plusieurs AttentionUneTete en parallele, sorties recollees puis
    repassees dans une couche lineaire (phase 13)."""

    def __init__(self, dim, n_tetes, dim_tete=None):
        super().__init__()
        dim_tete = dim_tete or dim // n_tetes
        self.tetes = nn.ModuleList([AttentionUneTete(dim, dim_tete) for _ in range(n_tetes)])
        self.recombine = nn.Linear(dim_tete * n_tetes, dim)

    def forward(self, x, masque=None):
        sorties, poids = [], []
        for tete in self.tetes:
            s, p = tete(x, masque)
            sorties.append(s)
            poids.append(p)
        sortie = self.recombine(torch.cat(sorties, dim=-1))
        return sortie, poids


def encodage_position_sinusoidal(longueur, dim):
    """Un vecteur par position, a additionner au vecteur du mot (phase 11).
    Frequences classiques (Vaswani et al.) : rien d'appris, une formule."""
    position = torch.arange(longueur).unsqueeze(1).float()
    freq = torch.exp(torch.arange(0, dim, 2).float() * (-torch.log(torch.tensor(10000.0)) / dim))
    pe = torch.zeros(longueur, dim)
    pe[:, 0::2] = torch.sin(position * freq)
    pe[:, 1::2] = torch.cos(position * freq)
    return pe
