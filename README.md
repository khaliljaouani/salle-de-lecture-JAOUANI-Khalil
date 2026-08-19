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

## Contenu

- `donnees.py` — téléchargement et réparation de la transmission (partagé par
  tous les actes)
- `acte1_heritage.py` — phases 0 et 1
- `acte2_detecteur_formes.py` — phases 2 à 9 (à venir)
- `acte3_attention.py` — phases 10 à 13 (à venir)
- `acte4_llm.py` — phases 14 à 17 (à venir)
- `analyse.py` — orchestrateur : lance les quatre actes à la suite
- `figures/` — graphiques produits par le code, référencés dans le rapport
- `RAPPORT.md` — ce que lit le Conseil : une section par phase
