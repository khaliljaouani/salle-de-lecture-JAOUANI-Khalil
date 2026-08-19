"""
Le detecteur de formes (acte 2) : embedding, puis un empilement de
convolutions dilatees (1, 2, 4, 8, ...) pour que le mot treize finisse par
voir le mot un sans jamais lire mot par mot (interdit par la salle des
calculs, phase 6). Normalisation et residus sont des parametres : la phase 7
bascule 'batch' -> 'layer', la phase 6 bascule 'residu' -> True.
"""

import torch
import torch.nn as nn


class NormCanal(nn.Module):
    """LayerNorm sur l'axe des canaux d'un tenseur [B, C, T] : une statistique
    par position et par exemple, jamais melangee avec le reste du lot."""

    def __init__(self, canaux):
        super().__init__()
        self.norm = nn.LayerNorm(canaux)

    def forward(self, x):               # x : [B, C, T]
        return self.norm(x.transpose(1, 2)).transpose(1, 2)


def bloc_norm(canaux, type_norm):
    if type_norm == "batch":
        return nn.BatchNorm1d(canaux)
    if type_norm == "layer":
        return NormCanal(canaux)
    raise ValueError(type_norm)


class BlocConvDilate(nn.Module):
    def __init__(self, canaux, dilation, type_norm, residu, dropout=0.0):
        super().__init__()
        self.conv = nn.Conv1d(canaux, canaux, kernel_size=3, padding=dilation,
                               dilation=dilation)
        self.norm = bloc_norm(canaux, type_norm)
        self.residu = residu
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        y = self.dropout(torch.relu(self.norm(self.conv(x))))
        return x + y if self.residu else y


class DetecteurFormes(nn.Module):
    def __init__(self, taille_vocab, n_classes, dim=64, dilations=(1, 2, 4, 8, 16, 32),
                 type_norm="batch", residu=False, dropout=0.0, dropout_emb=0.0):
        super().__init__()
        self.embedding = nn.Embedding(taille_vocab, dim, padding_idx=0)
        self.dropout_emb = nn.Dropout(dropout_emb)
        self.couches = nn.ModuleList(
            [BlocConvDilate(dim, d, type_norm, residu, dropout) for d in dilations])
        self.classifieur = nn.Linear(dim, n_classes)
        self.dilations = list(dilations)

    def receptif(self):
        """Table couche par couche : ce que chaque couche ajoute a l'etendue
        vue par une sortie (noyau 3, dilatation d -> +2d de chaque cote)."""
        total, table = 1, []
        for d in self.dilations:
            ajout = 2 * d
            total += ajout
            table.append((d, ajout, total))
        return table

    def forward(self, x, renvoyer_plongement=False):
        masque = (x != 0).unsqueeze(1).float()            # [B, 1, T]
        h = self.dropout_emb(self.embedding(x)).transpose(1, 2)  # [B, dim, T]
        for couche in self.couches:
            h = couche(h)
        h_masque = h * masque
        longueurs = masque.sum(dim=2).clamp(min=1)          # [B, 1]
        moyenne = h_masque.sum(dim=2) / longueurs.squeeze(1).unsqueeze(1)
        logits = self.classifieur(moyenne)
        if renvoyer_plongement:
            return logits, h
        return logits
