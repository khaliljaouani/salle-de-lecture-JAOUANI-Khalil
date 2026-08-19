"""
Bureau d'Analyse Terrestre - la salle de lecture (partie 2-2).

Se relance d'une traite dans un dossier vide : python analyse.py
Telecharge la transmission, puis enchaine les quatre actes.
"""

import donnees
import acte1_heritage

if __name__ == "__main__":
    df = donnees.charger()

    d = acte1_heritage.phase0(df)
    acte1_heritage.phase1_extraits(d)

    # Actes 2 a 4 : ajoutes phase apres phase, au fil du rapport.
