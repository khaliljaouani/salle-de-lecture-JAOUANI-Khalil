"""
Bureau d'Analyse Terrestre - la salle de lecture (partie 2-2).

Se relance d'une traite dans un dossier vide : python analyse.py
Telecharge la transmission, puis enchaine les quatre actes.

Attention au budget de calcul (rappele dans RAPPORT.md) : sans carte
graphique, l'acte 2 (entrainements repetes, dont un a lot de 4) et l'acte 4
(un modele de langue emprunte, distilgpt2) representent a eux deux plus
d'une heure de calcul CPU. Chaque acte peut aussi se relancer seul :
python -c "import acte2_detecteur_formes as a2, donnees; df=donnees.charger(); a2.phase3(df)"
"""

import os

import torch

import donnees
import acte1_heritage
import acte2_detecteur_formes as acte2
import acte3_attention as acte3
import acte4_llm as acte4

if __name__ == "__main__":
    df = donnees.charger()

    # --- Acte 1 : l'heritage ---------------------------------------------
    d = acte1_heritage.phase0(df)
    acte1_heritage.phase1_extraits(d)

    # --- Acte 2 : le detecteur de formes -----------------------------------
    acte2.phase2(df)
    r = acte2.phase3(df)
    acte2.phase4(r)
    acte2.phase5(r)
    torch.set_num_threads(os.cpu_count())
    r.update(acte2.phase6(r))
    r.update(acte2.phase7(r))
    r8 = acte2.phase8(r)
    acte2.phase9(r, r8)

    # --- Acte 3 : l'attention codee a la main -------------------------------
    r10 = acte3.phase10()
    acte3.phase11(r10)
    acte3.phase12()
    acte3.phase13(r10)

    # --- Acte 4 : emprunter un cerveau terrien ------------------------------
    r14 = acte4.phase14()
    acte4.phase15()
    acte4.phase16(r14["s"])
    acte4.phase17()
