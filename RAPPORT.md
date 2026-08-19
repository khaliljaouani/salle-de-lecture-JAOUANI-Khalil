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

**L'architecture, utilisée sans changer sa forme du début à la fin de
l'acte** : un embedding, puis un empilement de convolutions 1D **dilatées**
(dilatation 1, 2, 4, 8, 16, 32 — chaque couche double la portée de la
précédente), une normalisation et une non-linéarité par couche, un pooling
moyen qui ignore le remplissage (`<pad>`), un classifieur linéaire. Le
paramètre `type_norm` (`batch`/`layer`) et le paramètre `residu`
(`True`/`False`) sont ceux que les phases 6 et 7 vont faire bouger — voir
`modele2.py`.

### Phase 2 — Le test d'acceptation du Bureau

**Le montage a passé le test du premier coup** : avec 4 couches dilatées
(1, 2, 4, 8), normalisation par position (`layer`) et résidus activés,
**434 itérations** ont suffi pour apprendre les 8 relevés par cœur (perte
`< 0,0002`, 8/8 prédictions justes). Aucun changement n'a été nécessaire —
ce qui n'était pas garanti : voir plus bas ce que ce résultat *ne* prouve
pas.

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

### Phase 4 — Le carnet de pannes

### Phase 5 — Le budget de calcul

### Phase 6 — Le champ de vision du modèle

### Phase 7 — Quatre relevés à la fois

### Phase 8 — Le Conseil a lu trois relevés

### Phase 9 — Rendre des comptes sur trois décisions

---

## Acte 3 — Le Bureau apprend à relire

### Phase 10 — Chaque mot interroge les autres

### Phase 11 — Le Conseil mélange vos mots

### Phase 12 — Le Conseil demande la facture

### Phase 13 — Deux regards sur le même relevé

---

## Acte 4 — Emprunter un cerveau terrien

### Phase 14 — Le cerveau emprunté, et sa facture

### Phase 15 — Le Conseil pose des questions, vous citez vos sources

### Phase 16 — Faire entrer le tout dans le vaisseau

### Phase 17 — Le faux témoignage
