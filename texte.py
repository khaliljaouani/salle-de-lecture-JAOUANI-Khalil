"""
Le decoupage utilise depuis l'acte 2 : un tokenizer mot par mot ecrit a la
main, un vocabulaire appris sur l'apprentissage seul, un encodage en indices
avec padding/troncature a une longueur fixe. Reutilise tel quel par les
actes 2, 3 et 4 (phase 14) pour que les comparaisons restent valides.
"""

import re

import torch

MOT = re.compile(r"[a-z']+")
PAD, UNK = "<pad>", "<unk>"


def tokenise(texte, interdits=None):
    mots = MOT.findall(str(texte).lower())
    if interdits:
        mots = [m for m in mots if m not in interdits]
    return mots


class Vocabulaire:
    """Construit sur les seuls textes d'apprentissage qu'on lui donne.

    `interdits` (phase 8, acte 2) : un ensemble de mots retires AVANT tout --
    ni le vocabulaire ni l'encodage ne les voient jamais.
    """

    def __init__(self, textes, taille_max=20000, freq_min=2, interdits=None):
        self.interdits = interdits
        compte = {}
        for t in textes:
            for mot in tokenise(t, interdits):
                compte[mot] = compte.get(mot, 0) + 1
        mots = [m for m, c in sorted(compte.items(), key=lambda kv: -kv[1])
                if c >= freq_min][:taille_max - 2]
        self.mot_vers_id = {PAD: 0, UNK: 1}
        for m in mots:
            self.mot_vers_id[m] = len(self.mot_vers_id)
        self.id_vers_mot = {i: m for m, i in self.mot_vers_id.items()}

    def __len__(self):
        return len(self.mot_vers_id)

    def encode(self, texte, longueur):
        ids = [self.mot_vers_id.get(m, 1)
               for m in tokenise(texte, self.interdits)][:longueur]
        ids += [0] * (longueur - len(ids))
        return ids

    def mots(self, texte):
        return tokenise(texte, self.interdits)


def encoder_lot(vocab, textes, longueur):
    return torch.tensor([vocab.encode(t, longueur) for t in textes], dtype=torch.long)
