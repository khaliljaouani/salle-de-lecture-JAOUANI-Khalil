# Le Bureau d'Analyse Terrestre — la salle de lecture

Partie 2 du projet : attention, Transformers et réutilisation de modèles, sur
les 88 875 relevés de la sonde Klaxo-3.

Framework imposé : **PyTorch**.

## Lancer

```bash
pip install -r requirements.txt
python analyse.py
```

Le script télécharge la transmission lui-même. Le fichier de données
(15 Mo) reste hors du dépôt.

**Budget de calcul** (rappelé dans `RAPPORT.md`, phase 5) : sans carte
graphique, l'acte 2 (plusieurs réentraînements, dont un à lot de 4) et
l'acte 4 (un modèle de langue emprunté, `distilgpt2`, téléchargé au premier
lancement) représentent à eux deux plus d'une heure de calcul CPU au total.
Chaque acte peut aussi se relancer seul, par exemple :

```bash
python -c "import donnees, acte2_detecteur_formes as a2; df=donnees.charger(); r=a2.phase3(df)"
```

## Contenu

- `donnees.py` — téléchargement et réparation de la transmission (partagé par
  tous les actes)
- `texte.py` — tokenizer mot par mot et vocabulaire, partagés par les actes 2 à 4
- `entrainement.py` — découpe, boucle d'entraînement et mesures, partagés par l'acte 2
- `modele2.py` — le détecteur de formes (convolutions dilatées) de l'acte 2
- `modele3.py` — l'attention codée à la main de l'acte 3
- `acte1_heritage.py` — phases 0 et 1
- `acte2_detecteur_formes.py` — phases 2 à 9
- `acte3_attention.py` — phases 10 à 13
- `acte4_llm.py` — phases 14 à 17 (modèle emprunté : `distilgpt2`)
- `analyse.py` — orchestrateur : lance les quatre actes à la suite
- `figures/` — graphiques produits par le code, référencés dans le rapport
- `checkpoints/` — poids sauvegardés par l'acte 4 (hors dépôt, régénérés par le code)
- `RAPPORT.md` — ce que lit le Conseil : une section par phase
# salle-de-lecture-JAOUANI-Khalil
