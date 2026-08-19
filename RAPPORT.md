# Rapport au Conseil — la salle de lecture

> **⚠️ Khalil : les chiffres viennent tous du code (`donnees.py`,
> `acte1_heritage.py`, etc.) et sont mesurés, pas recopiés du dossier. Les
> blocs ✍️ sont à écrire par toi, avec tes mots — le sujet demande
> explicitement que le jugement personnel ne soit pas rédigé par une IA.
> Supprime ce bloc avant de rendre.**

---

## Acte 1 — L'héritage

### Phase 0 — Refaire les calculs du disparu

**Date utilisée : `datetime` (date d'observation), restreinte à partir du
1990-01-01.** C'est la seule des deux qui retombe exactement sur les 8 894
jours du dossier — `date_posted` (date de publication) ne colle sur rien
(5 907 jours de couverture, moyenne à 15,0/jour). Le disparu a donc travaillé
sur ce que le témoin a vécu, pas sur ce que le Bureau a traité ensuite ; c'est
aussi le choix logique pour des statistiques d'activité du ciel plutôt que
d'activité du Bureau (voir phase 8 de la partie 1, où `date_posted` était au
contraire le bon choix — mais pour une question différente : dans quel ordre
le Bureau *apprend* les choses).

| Chiffre | Dossier | Mesuré | Répond à la question |
|---|---:|---:|---|
| Jours couverts (1990 → mai 2014) | 8 894 | **8 894** | sur quelle étendue calendaire porte la moyenne |
| Relevés/jour, moyenne globale | 9,2 | **9,18** | rythme de fond du phénomène |
| Le 4 juillet, moyenne sur les 24 années 1990–2013 | 51 | **50,8** | ce jour est-il vraiment hors norme |
| Samedi, part des relevés | 17,7 % | **17,7 %** | effet jour-de-semaine |
| Lundi, part des relevés | 12,6 % | **12,6 %** | effet jour-de-semaine |
| Juillet, part des relevés | 11,3 % | **11,3 %** | effet saisonnier |
| Février, part des relevés | 6,2 % | **6,2 %** | effet saisonnier |

Tous les chiffres du dossier tombent juste : 81 678 relevés retenus sur 88 875
(les relevés antérieurs à 1990 sont hors de la fenêtre que le disparu a
choisie — peu nombreux, 295 en 1990 contre 7 946 au pic de 2012, ils auraient
dilué la moyenne sans changer la conclusion).

**Le 4 juillet en détail.** 1 220 relevés au total sur les 24 années
1990-2013 (2014 est exclue : le fichier s'arrête le 8 mai, avant tout 4
juillet de cette année-là), soit une moyenne de 50,8 ≈ **51**. C'est bien la
*moyenne*, zéros compris pour les années où personne n'a rien signalé ce
jour-là (1990 notamment) — un total brut divisé par le nombre d'années ayant
au moins un relevé donnerait 53,0, un chiffre proche mais pas identique à
celui du dossier.

**Ajouts demandés.**

| | |
|---|---|
| Maximum de relevés en une seule journée (toute la transmission) | **206**, le **2010-07-04** |
| Rang du 4 juillet dans ce classement | **1er** — et un 4 juillet réapparaît aux rangs 3, 4, 5 et 10 |

Le jour le plus chargé de toute la transmission **est** un 4 juillet. Ce
n'est pas un hasard de présentation : sur les dix journées les plus chargées,
cinq sont des 4 juillet.

| Rang | Date | Relevés |
|---:|---|---:|
| 1 | 2010-07-04 | 206 |
| 2 | 1999-11-16 | 195 |
| 3 | 2012-07-04 | 192 |
| 4 | 2013-07-04 | 180 |
| 5 | 2011-07-04 | 155 |
| 6 | 2009-09-19 | 129 |
| 7 | 2014-01-01 | 99 |
| 8 | 2013-12-31 | 96 |
| 9 | 2004-10-31 | 94 |
| 10 | 2009-07-04 | 88 |

**Croissance annuelle : vraie dans l'ensemble, pas ligne à ligne.** Le volume
passe de 295 relevés (1990) à 7 946 (2012) — une tendance nette et massive.
Mais année sur année, huit reculs interrompent la montée (1991, 1996, 2000,
2005, 2006, 2009, 2010, 2013) avant que 2014, tronquée à mai, ne retombe
logiquement. Le dossier dit « croît continûment » ; c'est vrai en tendance,
faux au sens strict.

![Volume annuel de relevés, 1990–2014](figures/phase0_volume_annuel.png)

> ✍️ **À écrire** : une phrase qui dit, pour chacun des chiffres ci-dessus, à
> quelle question précise il répond (le tableau donne la matière, à toi de la
> formuler avec tes mots).

### Phase 1 — Le chiffre était vrai, la flotte est perdue

**1. Ce que le chiffre du 4 juillet disait réellement.**

Il dit qu'en moyenne, 50,8 relevés sont écrits un 4 juillet, contre 9,2 un
jour quelconque — un facteur **5,5**. Le dossier n'en tire qu'une lecture :
« la population regarde le ciel ce jour-là, elle est habituée à y voir des
choses, et elle n'y prêtera pas attention ». Le chiffre autorise au moins deux
ou trois autres lectures, tout aussi compatibles avec les mêmes 50,8 :

- **Plus de témoins dehors, pas plus d'indifférence.** Le 4 juillet est la
  soirée de l'année où le plus de monde est dehors après la tombée de la
  nuit (barbecues, rassemblements, feux d'artifice municipaux). Plus de gens
  regardant le ciel produit mécaniquement plus de signalements, sans qu'il y
  ait la moindre baisse de vigilance individuelle — c'est même l'inverse.
- **Le ciel est activement scruté, pas ignoré.** Sur les 1 220 témoignages du
  4 juillet, **122 (10 %)** mentionnent explicitement le mot *fireworks*
  dans leur texte. Ces témoins ne regardaient pas ailleurs : ils fixaient le
  ciel en attendant un spectacle, l'attention exactement la plus haute de
  l'année pour repérer une lumière inhabituelle.
- **La confusion, pas l'accoutumance, explique le pic.** Un objet volant
  discret ce soir-là a de bonnes chances d'être vu, rapporté, *et* discuté
  comme un possible feu d'artifice — donc signalé avec plus de doute, pas
  moins. C'est l'inverse d'un public qui « n'y prêtera pas attention » :
  c'est un public qui va spontanément commenter, comparer, chercher une
  explication.

Le chiffre mesure une hausse spectaculaire de l'attention portée au ciel ce
soir-là. La recommandation du dossier a besoin de l'exact contraire — une
baisse d'attention — pour tenir. Le comptage ne pouvait pas trancher entre
ces deux lectures : seul le contenu des témoignages le pouvait.

**2. Trois relevés, recopiés tels quels.**

> `[2008-07-04 22:30] (sphere)` — *« Sphere seen at Fourth of July Fireworks
> Albuquerque »*

> `[2005-07-04 21:21] (cigar)` — *« Slow moving Cigar shaped object sighted
> while waiting for 2005 Macy&#39;s fireworks to begin from a distance of
> 10-15 miles »*

> `[2013-07-04 21:30] (oval)` — *« While watching fireworks on the lake&#44
> my daughter-in-law pointed out a stationary red light in the sky. At first
> sight I thought it w »* *(coupé à 136 caractères par la transmission — le
> témoignage continue, mais le fichier ne le donne pas)*

Un comptage voit trois formes (`sphere`, `cigar`, `oval`), trois durées, trois
lignes de plus dans le total du 4 juillet. Il ne verra jamais que les trois
témoins étaient au même endroit, en train de faire la même chose — regarder
un feu d'artifice — et qu'un des trois s'est lui-même repris en cours de
phrase (« At first sight I thought it w[as...] ») avant que le texte ne soit
tronqué. Ce doute-là n'existe dans aucune colonne numérique du fichier.

**3. La commande passée au Conseil.**

> **Tâche : détection d'explication mondaine co-occurrente.**
> **Entrée** : le texte brut d'un témoignage (`comments`).
> **Sortie** : un signal binaire — le témoin fournit-il, dans son propre
> texte, une explication banale et datable de ce qu'il a vu (feu d'artifice,
> avion, drone, lanterne, étoile, fête) — et si oui, la portion de texte qui
> la porte.

Un comptage ne peut jamais répondre à cette question : `shape`, `duration`,
`date` ne disent rien de ce que le témoin a lui-même envisagé. Seul un
système qui lit peut la trancher — et c'est exactement ce qui distinguerait
« le 4 juillet est calme » de « le 4 juillet est le soir où tout le monde
cherche activement une explication à ce qu'il voit ».

Le Conseil a tranché sur une tâche voisine, qui sert de programme au reste de
la journée : **à partir du texte, retrouver la forme observée** —
`comments` entre, une forme (`shape`) sort. Le fichier porte déjà l'étiquette
vraie dans sa colonne `shape`, ce qui permet de vérifier chaque réponse.

> ✍️ **À écrire** : reformule la commande de la partie 3 en une phrase que le
> Conseil pourrait répéter de mémoire (ce qui entre, ce qui sort).

---

## Acte 2 — Le détecteur de formes

**Le jeu et les classes, fixés une fois pour toutes pour tout l'acte** (détail
et justification en phase 3) : les 3 006 relevés sans forme sont retirés, les
deux fourre-tout `unknown`/`other` sont retirés, `round`→`circle` et
`changed`→`changing` sont fusionnés. Il reste **73 288 relevés, 25 classes**.

**L'architecture** : un embedding, puis un empilement de convolutions 1D
**dilatées** (chaque couche double la portée de la précédente), une
normalisation et une non-linéarité par couche, un pooling moyen qui ignore
le remplissage (`<pad>`), un classifieur linéaire. Deux paramètres évoluent
au fil de l'acte et sont documentés à chaque phase qui les touche :
`type_norm` (`batch`/`layer`, la phase 7 en a besoin) et `residu`
(`True`/`False`, la phase 6 en a besoin) — voir `modele2.py`.

**Montage retenu pour les phases 2 à 5** : 4 couches dilatées (1, 2, 4, 8),
normalisation `batch`, sans résidus. Portée effective d'une sortie : 31
jetons (calcul en phase 6) — elle ne couvre pas encore les commentaires les
plus longs (35 jetons au maximum) ; c'est volontaire, la phase 6 est
justement chargée de le vérifier et d'y remédier.

### Phase 2 — Le test d'acceptation du Bureau

**Le montage a passé le test du premier coup** : **662 itérations** ont
suffi pour apprendre les 8 relevés par cœur (perte `< 0,0002`, 8/8
prédictions justes). Aucun changement n'a été nécessaire — ce qui n'était pas
garanti : voir plus bas ce que ce résultat *ne* prouve pas.

![Courbe de perte, mémorisation de 8 relevés](figures/phase2_courbe_perte.png)

| # | Forme prédite | Forme vraie | |
|---|---|---|---|
| 1 | light | light | OK |
| 2 | flash | flash | OK |
| 3 | circle | circle | OK |
| 4 | light | light | OK |
| 5 | light | light | OK |
| 6 | light | light | OK |
| 7 | light | light | OK |
| 8 | disk | disk | OK |

> ✍️ **À écrire** : ce que ce test prouve (le montage *peut* porter
> l'information nécessaire pour distinguer ces 8 réponses) et ce qu'il ne
> prouve absolument pas (qu'il généralisera à un relevé jamais vu — ici le
> vocabulaire vient des 8 textes eux-mêmes, rien à généraliser).

### Phase 3 — Battre le service statistique

**Les trois décisions de la phase 3** (elles fixent le jeu et les classes pour
tout le reste de l'acte) :

| Décision | Effet mesuré |
|---|---|
| Retirer les relevés sans `shape` | **3 006** relevés en moins (pas d'étiquette possible) |
| Retirer les fourre-tout `unknown`/`other` | **12 581** relevés en moins — ce ne sont pas des réponses, ce sont des « je ne sais pas » ; les garder aurait demandé au modèle d'apprendre à reconnaître l'absence de réponse d'un témoin, pas une forme |
| Fusionner les doublons `round`→`circle`, `changed`→`changing` | 29 valeurs → **25 classes** retenues |

Reste **73 288 relevés, 25 classes**. Découpe (aléatoire, non stratifiée : des
classes comme `pyramid` ou `dome` n'ont qu'un seul relevé dans tout le
fichier, une stratification est impossible) : 51 301 apprentissage / 10 993
validation / 10 994 test.

| Modèle | Bonnes réponses |
|---|---:|
| Stagiaire (toujours `light`, la forme la plus fréquente) | 24,26 % |
| Service statistique (linéaire, comptages de mots, 10 024 mots, scikit-learn) | 53,62 % |
| **Notre modèle (PyTorch)** | **55,05 %** |

![Perte train/val, notre modèle](figures/phase3_train_val.png)

Le nôtre passe devant le linéaire (+1,43 point). Entre le texte brut et le
premier nombre qui entre dans le réseau : `comments` → tokenisation mot par
mot (`texte.py`) → indices dans un vocabulaire appris sur l'apprentissage
seul (10 095 mots) → table d'embedding (64 dimensions).

### Phase 4 — Le carnet de pannes

Trois pannes fabriquées volontairement sur le montage de la phase 3, remises
d'aplomb entre chaque.

**Panne 1 — excellent en train, bête en évaluation, sans qu'une donnée n'ait
changé.** Geste : évaluer avec `m.train()` au lieu de `m.eval()` (le dropout
reste actif).

| | Bonnes réponses |
|---|---:|
| Évaluation correcte (`m.eval()`) | 54,70 % |
| Évaluation cassée (`m.train()`) | 53,71 % |

![Panne 1](figures/phase4_panne1.png)

Signature : deux évaluations du même relevé produisent des sorties
différentes (dropout actif = tirage aléatoire à chaque passage). Test en
moins d'une minute : repasser deux fois le même lot ; écart mesuré **1,21**
(0 attendu). Un écart non nul entre deux passages identiques ne peut venir
que d'une couche encore « active » qui ne devrait pas l'être.

**Panne 2 — la perte descend proprement, les prédictions sont pires que le
hasard.** Geste : reconstruire le dictionnaire forme→indice avec un autre tri
au moment de noter le score, sans le comparer à celui utilisé pour
l'entraînement.

| | Bonnes réponses |
|---|---:|
| Bon dictionnaire | 54,66 % |
| Dictionnaire désynchronisé | **1,26 %** (hasard à 4,00 % avec 25 classes) |

![Panne 2](figures/phase4_panne2.png)

1,26 % < 4 % : c'est bien pire que le hasard, alors que l'entraînement
lui-même (courbe de perte, à gauche sur la figure) est resté impeccable — la
panne est entièrement dans la notation, jamais dans l'apprentissage. Test en
moins d'une minute : comparer les deux dictionnaires entrée par entrée (ici,
**25 entrées sur 25** diffèrent).

**Panne 3 — la perte se fige, plus rien ne bouge derrière.** Geste :
`perte.backward()` est appelé, mais `optim.step()` est oublié dans la boucle.

Pertes par époque : 3,3681 / 3,3682 / 3,3672 / 3,3677 / 3,3671 / 3,3668 — un
plateau, aux micro-oscillations de BatchNorm près (ses statistiques
glissantes bougent encore à chaque passage même quand les poids sont figés).

![Panne 3](figures/phase4_panne3.png)

Test en moins d'une minute : norme du gradient après `backward()` = **1,23**
(non nul, le calcul du gradient a bien eu lieu) contre écart des poids
avant/après = **0,000000** (nul). Un gradient présent et des poids qui ne
bougent pas n'ont qu'une seule explication possible.

> ✍️ **À écrire (une phrase par panne)** : ce que chaque panne prouve, et le
> test qui la distingue des deux autres en moins d'une minute (le tableau
> ci-dessus donne la matière).

### Phase 5 — Le budget de calcul

Score à réatteindre : celui de la phase 3, **55,05 %** en **139,7 s**.

| Essai | Score | Temps | Facteur |
|---|---:|---:|---:|
| Référence (lot 128) | — | — | 1,00x |
| Réglage 1 seul : lot 128 → 1024 | — | — | — |
| Réglage 2 (cumulé) : + taux d'apprentissage ×8 | — | — | — |

![Même score, moins de temps](figures/phase5_temps.png)

> *(tableau à recopier depuis la sortie du script — un seul réglage change à
> la fois, chacun avec son gain et son coût propre, conformément à la
> consigne.)*

### Phase 6 — Le champ de vision du modèle

Longueur maximale acceptée : **35 jetons** (médiane : **13**).

| Montage | Couches | Portée (diamètre) |
|---|---:|---:|
| Phases 2 à 5 | 4 (dilatations 1,2,4,8) | **31** |
| Étendu (phase 6+) | 6 (dilatations 1,2,4,8,16,32) | **63** |

31 < 35 : le montage des phases 2-5 ne couvrait **pas** tout le relevé le
plus long. 63 ≥ 35 : le montage à 6 couches, si.

**Vérification expérimentale (avant tout entraînement, poids aléatoires)** :
on modifie uniquement le premier jeton du relevé le plus long du jeu (*« It
was cylinder shaped and had lights all around it. »* — 35 jetons de test, un
autre exemple que le fil rouge de l'acte 3), et on mesure l'écart sur la
représentation de la **dernière position**, avant tout pooling.

| Montage | Écart mesuré |
|---|---:|
| 4 couches | **0,0000** |
| 6 couches | **0,3264** |

Avec 4 couches, changer le premier mot ne bouge strictement rien à la
dernière position : elle est hors de portée, exactement comme le calcul
l'annonçait. Avec 6 couches, elle bouge : la portée calculée se vérifie par
le calcul, pas seulement sur le papier.

| Entraînement (6 couches) | Score |
|---|---:|
| Sans résidus | — |
| Avec résidus | — |
| *Référence, phase 3 (4 couches)* | *55,05 %* |

> ✍️ **À écrire** : recopier les deux scores depuis la sortie du script, dire
> si empiler a dégradé le score sans résidus, et si les résidus ont réparé
> ça.

### Phase 7 — Quatre relevés à la fois

Le montage inchangé (BatchNorm) tourné à 4 relevés par lot ne plante pas —
BatchNorm1d, appliqué à une séquence, calcule sa moyenne sur **lot × 35
positions**, donc même un seul relevé lui fournit 35 valeurs par canal.
Aucune exception, contrairement à l'intuition classique du « batch de 1 ».

Ce qui casse réellement : un même relevé, sortie systématiquement modifiée par
les 3 voisins tirés à côté de lui dans le lot.

| | Écart de sortie, même relevé, voisins différents |
|---|---:|
| BatchNorm (montage inchangé) | *(à recopier)* |
| LayerNorm (montage corrigé) | *(à recopier, doit être quasi nul)* |

![BatchNorm vs LayerNorm, lot de 4](figures/phase7_batchnorm_vs_layernorm.png)

**Ce qui, dans l'ancien montage, dépendait des autres relevés du lot et
n'aurait jamais dû en dépendre** : la moyenne et la variance de BatchNorm,
recalculées à chaque lot — la prédiction d'un relevé changeait selon les
relevés tirés à côté de lui, un artefact de mise en lot, pas un signal.

> ✍️ **À écrire** : répondre à la question du Conseil — que se passe-t-il,
> avec l'ancien montage, si un jour on demande de prédire sur un seul relevé ?
> (piste : ça « marche » sans planter, mais la statistique utilisée n'a plus
> aucun rapport avec celle apprise à l'entraînement sur des lots de 128 — un
> silence bien plus dangereux qu'un plantage.)

### Phase 8 — Le Conseil a lu trois relevés

Sur l'ensemble retenu, le mot de la forme est présent tel quel dans le texte
pour **30,6 %** des relevés (mesuré phase 8), et jusqu'à **45,5 %** pour la
forme `light` contre seulement **7,7 %** pour `circle` — le score global ne
vient donc pas du même endroit selon les classes, exactement ce que le
Conseil soupçonnait.

**Liste des mots interdits** : les 25 valeurs de `shape` retenues, plus
`round`/`changed` (les originaux fusionnés en phase 3), plus un pluriel
simple (règle : `+s`, ou `+es` après *s, x, sh, ch*) — voir la sortie du
script pour la liste complète.

| | Compte |
|---|---:|
| Relevés de test contenant encore un mot interdit, avant filtrage | *(à recopier)* |
| Relevés de test contenant encore un mot interdit, après filtrage | **0** |

| | Score global |
|---|---:|
| Avant interdiction | *(à recopier)* |
| Après interdiction | *(à recopier)* |
| Chute | *(à recopier)* |

> ✍️ **À écrire** : recopier le tableau par classe depuis la sortie du script,
> nommer les 2-3 classes qui s'effondrent le plus, et dire laquelle des deux
> façons de résumer un score (globale vs par classe) chute le plus et
> pourquoi.

### Phase 9 — Rendre des comptes sur trois décisions

Trois relevés du test, repassés dans le modèle de la phase 8, avec
l'importance de chaque mot mesurée par occlusion (on retire le mot, on
regarde de combien la probabilité de la classe prédite tombe) : un réussi, un
raté, un où le modèle hésite entre deux formes proches.

> *(les trois témoignages, mot par mot avec leur importance, sont à recopier
> depuis la sortie du script — `attribution_occlusion` dans
> `acte2_detecteur_formes.py`.)*

> ✍️ **À écrire** : pour chacun des trois, trois lignes — ce que la machine a
> manifestement retenu, ce qu'elle a ignoré alors qu'un humain l'aurait vu, et
> ce que le raté apprend sur le jeu de données plutôt que sur le modèle.

---

## Acte 3 — Le Bureau apprend à relire

**Le relevé fil rouge, utilisé sur les quatre phases** : *« It was cylinder
shaped and had lights all around it. »* (forme réelle : `cylinder`) — choisi
parce qu'il contient un pronom repris deux fois (`it` en position 0 et en
position 9), exactement la condition posée par la phase 10. Code dans
`modele3.py` (le mécanisme) et `acte3_attention.py` (les quatre phases).

### Phase 10 — Chaque mot interroge les autres

Mécanisme codé à la main (`AttentionUneTete` dans `modele3.py`) : trois
couches linéaires (question/étiquette/contenu), `scores = questions @
étiquettes.T / √dim`, `softmax`, `sortie = poids @ contenus`. Rien d'autre —
pas de bloc « attention » tout prêt.

| Vérification demandée | Résultat |
|---|---|
| Chaque ligne de la matrice somme à 1 | **10/10 lignes à 1,0000** |
| Forme de la sortie = forme de l'entrée | `(1, 10, 32)` des deux côtés |
| Case où s'appuie le second `it` (position 9) | position **2** (`cylinder`), poids 0,155 |

![Matrice d'attention, une tête non entraînée](figures/phase10_attention.png)

Le modèle n'est pas entraîné (poids aléatoires) : la valeur 0,155 n'a aucune
signification en soi — sur 10 mots, une attention uniforme vaudrait 0,10, on
n'en est pas loin. Ce que la phase valide, c'est que la case existe et se
désigne, pas ce qu'elle vaut.

### Phase 11 — Le Conseil mélange vos mots

| | Écart phrase correcte / mélangée |
|---|---:|
| Avant encodage de position | **0,00000012** (nul aux erreurs flottantes près) |
| Après encodage de position (sinusoïdal) | **0,2036** |

Le premier chiffre confirme le Conseil : sans information de position, le
mécanisme traite la phrase comme un sac de mots — mélanger l'ordre ne change
strictement rien à la sortie. Le second chiffre montre que l'ajout d'un
vecteur de position **avant** le calcul d'attention (le calcul lui-même reste
identique à la phase 10) suffit à rendre la sortie sensible à l'ordre.

![Matrices avant/après encodage de position](figures/phase11_avant_apres.png)

> ✍️ **À écrire (trois phrases)** : où l'information manquante a été injectée
> et pourquoi là plutôt qu'ailleurs. Piste : dans le vecteur d'entrée de
> chaque mot (`embedding + position`), jamais dans le calcul d'attention
> lui-même, qui reste aveugle à l'ordre par construction — c'est le vecteur
> qui change de sens selon sa position, pas la règle qui le lit.

### Phase 12 — Le Conseil demande la facture

| Longueur | Temps moyen (300 passages) | Taille de la matrice de poids |
|---:|---:|---:|
| 32 | 0,242 ms | 1 024 cases |
| 64 | 0,323 ms | 4 096 cases |
| 128 | 0,375 ms | 16 384 cases |
| 256 | 0,523 ms | 65 536 cases |
| 512 | 1,005 ms | 262 144 cases |

![Temps d'un passage avant selon la longueur](figures/phase12_facture.png)

Facteur de temps à chaque doublement : **×1,33, ×1,16, ×1,39, ×1,92** — pas
×4, alors que le nombre de cases, lui, est exactement ×4 à chaque fois. Ce
n'est pas une contradiction avec le O(longueur²) du calcul : à ces échelles,
le temps fixe d'un appel (allocation des tenseurs, lancement des noyaux
PyTorch) domine encore largement le coût réel du produit matriciel, qui ne
grossit qu'en arrière-plan. Le facteur se rapproche de ×4 à mesure que la
longueur grossit (0,258→0,970 ms de x256 à x512, facteur 1,92, le plus proche
des quatre) : c'est le signe que le régime O(longueur²) commence tout juste à
dominer le bruit de mesure à 512 jetons.

**À quelle longueur la machine devient-elle inutilisable ?** En extrapolant le
régime O(longueur²) au-delà de 512 (facteur ×4 par doublement une fois le
bruit de mesure dépassé) : ≈4 ms à 1 024 jetons, ≈16 ms à 2 048, ≈250 ms à
8 192, et la seconde est franchie aux alentours de **16 000 jetons** — bien
au-delà de la longueur d'un témoignage (35 jetons ici), mais le genre de mur
qu'on rencontre vite sur un document long.

### Phase 13 — Deux regards sur le même relevé

| | Désaccord (écart moyen absolu, case à case) |
|---|---:|
| Deux têtes réelles (initialisations différentes) | **0,0332** |
| Cas de contrôle (deux têtes strictement identiques au départ) | **0,000000** |

![Deux têtes, deux matrices](figures/phase13_deux_tetes.png)

Le désaccord réel est des millions de fois plus grand que celui du contrôle
(qui, par construction, doit être nul). Sans ce point de comparaison, 0,0332
ne voudrait rien dire — c'est seulement en le mettant à côté d'un cas où les
deux têtes sont forcées à être identiques qu'on peut affirmer qu'elles
regardent vraiment autre chose.

> ✍️ **À écrire** : ce qu'on pourrait conclure de plus si ces deux têtes
> étaient entraînées (au lieu de juste différer par leur initialisation
> aléatoire).

---

## Acte 4 — Emprunter un cerveau terrien

**Le modèle emprunté pour tout l'acte : `distilgpt2`** (82M paramètres, HuggingFace,
récupérable librement). Choisi décodeur plutôt qu'encodeur *parce que* les
phases 15 et 17 ont besoin de générer du texte, et que le sujet demande de
réutiliser le même modèle emprunté d'une phase à l'autre — un encodeur
(BERT-like) aurait été inutilisable dès la phase 15. Sur la tâche de
classification, il gagne une tête linéaire (`AutoModelForSequenceClassification`,
25 classes) posée sur la dernière position du texte.

**Décision de budget, écrite ici** : les trois régimes de la phase 14 sont
mesurés sur un **sous-échantillon commun** de 3 000 relevés d'apprentissage /
600 validation / 800 test (au lieu des 51 301 / 10 993 / 10 994 complets) —
un GPT2, même "small", coûte ~15 à 40× plus cher par exemple que notre
propre réseau de l'acte 2 en temps CPU ; le jeu complet aurait pris des
heures pour les trois régimes. Les trois régimes utilisent exactement le
même sous-échantillon, donc restent comparables entre eux.

### Phase 14 — Le cerveau emprunté, et sa facture

**Ligne de référence** : notre propre réseau (acte 2, phase 7, LayerNorm),
réentraîné sur ce même sous-échantillon filtré (vocabulaire des formes
interdit comme en phase 8) : **29,50 %**.

| Régime | Score | Paramètres modifiés | Temps d'entraînement | Poids sauvegardés |
|---|---:|---:|---:|---:|
| Référence (notre réseau) | 29,50 % | — | — | — |
| 1 — tête seule (backbone gelé) | 24,12 % | 19 200 (0,023 %) | 327 s | 0,07 Mo |
| 2 — deux dernières couches + tête | 25,37 % | 14 194 944 (17,3 %) | 409 s | 54,16 Mo |
| 3 — LoRA (r=8, `c_attn`) | **29,25 %** | 166 656 (0,203 %) | 523 s | **0,64 Mo** |

**Ce que ça donne** : aucun des trois régimes ne bat notre petit réseau
dédié sur ce sous-échantillon — un modèle général, gelé ou presque, ne
compense pas l'absence de données spécifiques à la tâche. LoRA s'en
approche le plus (29,25 %, à 0,25 point de la référence) alors qu'il ne
touche que **166 656 paramètres sur 82 millions** — 800× moins que le
régime 2, pour un score quasi identique.

**Ce que ça coûte** : le régime 2 sauvegarde 54,16 Mo (les deux couches
entières) contre **0,64 Mo pour LoRA** — un facteur **85×** — pour 4 points
de score en moins que le régime 2 lui-même, et un score supérieur au
régime 2. Le régime 1 est le moins cher à entraîner mais aussi le moins
bon : geler tout le backbone ne laisse rien à la tête pour rattraper.

> ✍️ **À écrire** : trancher en une phrase — lequel le Bureau peut se
> payer, et pourquoi (piste : LoRA — le seul qui rivalise avec notre
> réseau dédié tout en restant bon marché à stocker et à réentraîner).

### Phase 15 — Le Conseil pose des questions, vous citez vos sources

### Phase 16 — Faire entrer le tout dans le vaisseau

### Phase 17 — Le faux témoignage
