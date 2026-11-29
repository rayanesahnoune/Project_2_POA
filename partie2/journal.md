# Journal de bord – Projet 2 partie 2 (HAI716I) – Sujet B : le jeu du tee-shirt
 
## Présentation
- Sujet choisi : B, le jeu du tee-shirt. Je l'ai choisi parce qu'il ressemble à la sélection
  de la partie 1 (une population qui évolue), et que le résultat se voit bien sur des courbes.
- Principe : 100 agents portent un tee-shirt rouge ou bleu. À chaque tour, ils se rencontrent
  deux par deux au hasard et gagnent 1 point s'ils ont la même couleur. Ensuite, chacun garde
  ou change sa couleur selon sa règle. On regarde si tout le monde finit de la même couleur.
- Lien avec les systèmes multi-agents : une convention apparaît sans chef et sans que personne
  ne voie toute la population.

## Protocole
 
| Paramètre | Valeur | Pourquoi |
|---|---|---|
| Population N | 100 | nombre pair (tout le monde a un partenaire), assez grand pour une vraie population |
| Mémoire m | 10 | assez pour ne pas changer au moindre hasard, assez court pour réagir vite |
| Tours maximum | 1 000 | au-delà, on considère que la partie ne converge pas |
| Graines | 200 (0 à 199) | assez de parties pour calculer des pourcentages fiables |
| Gain | 1 si même couleur, 0 sinon | règle du cours |
| Égalité | l'agent garde sa couleur | pour ne favoriser ni le rouge ni le bleu |
| Ordre dans un tour | tout le monde observe, puis tout le monde change | pour que l'ordre des agents ne change pas le résultat |
| Convergence | les 100 agents ont la même couleur | définition du sujet |
 
**Représentation d'un agent :** sa couleur, son dernier gain, et ce qu'il a vu chez ses partenaires
de deux façons : sa **mémoire** (les m dernières couleurs seulement) et son **compte** (tout depuis le début).

**Mémoire individuelle :** chaque agent a sa propre mémoire, remplie uniquement avec les couleurs
de ses propres partenaires. La mémoire n'est pas partagée et aucun agent ne voit la population entière
(consigne du cours). La part de rouge dans toute la population ne sert qu'à mesurer le résultat,
jamais à la décision d'un agent.

## Règles du cours
 
### HCR (plus forte récompense cumulée)
- Règle : l'agent regarde ses 10 dernières rencontres et calcule ce que chaque couleur lui aurait
  rapporté (porter rouge gagne à chaque fois que le partenaire était rouge). Il prend la couleur
  qui aurait rapporté le plus. En pratique : la couleur qu'il a le plus vue récemment.
- Origine : CM5, Shoham et Tennenholtz.
- Devrait bien marcher : quand une couleur commence à dominer, car tous la voient souvent
  et l'adoptent vite (effet boule de neige).
- Devrait mal marcher : quand la population est très partagée (50/50), car les mémoires
  sont mélangées et les agents hésitent.

### MAJORITÉ SIMPLE
- Règle : l'agent change de couleur s'il a vu, depuis le début de la partie, plus de partenaires
  de l'autre couleur que de la sienne. Il compte tout son historique.
- Origine : CM5, Walker et Wooldridge.
- Devrait bien marcher : quand il faut de la stabilité : un peu de hasard ne le fait pas changer.
- Devrait mal marcher : quand la situation change, car il traîne tout son passé et réagit plus
  lentement que HCR.

## Étape 1 – Le jeu de base

### Commandes
```bash
python3 main.py --regles HCR MAJORITE
python3 main.py --regles HCR MAJORITE --courbes 5 --graines 5
```
Paramètres : N = 100, m = 10, 1 000 tours maximum, graines 0 à 199 (tableau) et 0 à 4 (courbes).

### Résultats

![Étape 1 – tableau](captures/etape1_tableau.png)

| Règle | Converge | Tours moyens | Médiane | Max | Rouge gagne | Majorité initiale gagne |
|---|---|---|---|---|---|---|
| HCR | 100 % | 22,1 | 21 | 47 | 50,0 % | 94,6 % |
| MAJORITÉ | 100 % | 25,8 | 23 | 107 | 50,5 % | 93,5 % |

![Étape 1 – courbes](captures/etape1_courbes.png)

- Les deux règles convergent toujours : une convention apparaît dans les 200 parties.
- HCR converge un peu plus vite que MAJORITÉ (22 tours contre 26 en moyenne), comme prévu dans les
  fiches : HCR oublie le passé et suit la tendance récente, alors que MAJORITÉ traîne tout son historique.
  Le pire cas de MAJORITÉ (107 tours) est deux fois plus long que celui de HCR (47).
- Sur les courbes, toutes les parties partent autour de 50 % puis filent vers 0 % ou 100 %.
  MAJORITÉ avance par paliers : après un nombre pair de rencontres, beaucoup d'agents sont à égalité
  et gardent leur couleur.

### Question : quelle couleur l'emporte ?

**Aucune : le rouge gagne une fois sur deux (50 % avec HCR, 50,5 % avec MAJORITÉ).**

Le jeu est symétrique : le gain est le même pour deux rouges que pour deux bleus, et les règles
gardent la couleur en cas d'égalité, donc rien ne favorise une couleur.

C'est le **hasard du départ** qui décide : la couleur légèrement majoritaire au tour 0 gagne dans
environ 94 % des parties. Un petit avantage au départ fait boule de neige : plus une couleur est
fréquente, plus les agents la rencontrent, plus ils l'adoptent. Les quelques parties où la
minorité gagne viennent du hasard des premières rencontres, quand l'écart de départ est très faible.
## Étape 2 – Nouvelles règles
 
J'ajoute quatre règles absentes du cours. Je les ai choisies pour comparer deux familles :
les règles **sans mémoire**, qui ne regardent que le dernier partenaire (IMITATION, IMITATION_PROBA, WSLS),
et une règle **avec mémoire mais plus prudente** que HCR (SEUIL).

### IMITATION
- Règle : l'agent prend la couleur de son dernier partenaire.
- Origine : imitation simple, la règle la plus naïve possible.
- Devrait bien marcher : elle réagit tout de suite, sans attendre d'accumuler des observations.
- Devrait mal marcher : quand un rouge rencontre un bleu, les **deux** copient l'autre en même temps,
  donc ils échangent simplement leurs couleurs : la part de rouge risque de ne jamais bouger.

### IMITATION_PROBA (imitation hésitante)
- Règle : si le dernier partenaire portait l'autre couleur, l'agent la copie une fois sur deux.
- Origine : « modèle de l'électeur » (voter model), un modèle classique d'opinion.
- Devrait bien marcher : le hasard casse l'échange systématique d'IMITATION, donc elle devrait converger.
- Devrait mal marcher : elle n'a pas de mémoire et ne suit pas la majorité, elle avance au hasard,
  donc elle devrait être lente.

### WSLS (gagner-rester, perdre-changer)
- Règle : si l'agent a gagné au dernier tour (même couleur que son partenaire), il garde sa couleur ;
  sinon il change.
- Origine : Nowak et Sigmund (1993), c'est PAVLOV de la partie 1.
- Devrait bien marcher : deux agents qui se ressemblent ne bougent plus.
- Devrait mal marcher : quand un rouge rencontre un bleu, les deux perdent, donc les deux changent :
  ils échangent leurs couleurs, comme avec IMITATION.

### SEUIL
- Règle : l'agent change seulement si au moins 70 % de sa mémoire récente est de l'autre couleur.
- Origine : majorité qualifiée, une variante prudente de HCR.
- Devrait bien marcher : il ne change pas sur un simple coup de hasard, donc il devrait toujours converger.
- Devrait mal marcher : il attend une forte majorité avant de bouger, donc il devrait être plus lent que HCR.
 
### Commande
```bash
python3 main.py --regles HCR MAJORITE IMITATION IMITATION_PROBA WSLS SEUIL
python3 main.py --regles IMITATION WSLS IMITATION_PROBA SEUIL --courbes 3 --graines 3 --max-tours 300
```
Paramètres : N = 100, m = 10, 1 000 tours maximum, graines 0 à 199 (les mêmes qu'à l'étape 1).

### Résultats

![Étape 2 – tableau](captures/etape2_tableau.png)

| Règle | Converge | Tours moyens | Médiane | Max | Majorité initiale gagne |
|---|---|---|---|---|---|
| HCR | 100 % | 22,1 | 21 | 47 | 94,6 % |
| MAJORITÉ | 100 % | 25,8 | 23 | 107 | 93,5 % |
| IMITATION | **0 %** | – | – | – | – |
| IMITATION_PROBA | 100 % | **267,9** | 214,5 | 975 | 57,6 % |
| WSLS | **0 %** | – | – | – | – |
| SEUIL | 100 % | 28,6 | 27 | 61 | 92,4 % |

![Étape 2 – courbes](captures/etape2_courbes.png)

### Comparaison avec l'étape 1

1. **IMITATION et WSLS ne convergent jamais.** Sur les courbes, la part de rouge est parfaitement plate :
   avec la graine 0, elle reste à 52 % pendant 1 000 tours. Quand un rouge rencontre un bleu, les deux
   changent en même temps (IMITATION : chacun copie l'autre ; WSLS : les deux ont perdu). Ils échangent
   donc leurs couleurs, et le nombre de rouges ne change jamais. Quand deux agents de même couleur se
   rencontrent, personne ne change. La part de rouge est donc **figée** : aucune convention ne peut apparaître.

2. **IMITATION_PROBA converge toujours, mais 12 fois plus lentement que HCR** (268 tours en moyenne, et
   jusqu'à 975). Le hasard (copier une fois sur deux) casse l'échange systématique. Mais sans mémoire,
   la règle ne suit pas la majorité : la part de rouge avance au hasard (les courbes zigzaguent).
   C'est pour ça que la majorité de départ ne gagne que dans 58 % des cas, contre 95 % pour HCR.

3. **SEUIL converge toujours, un peu plus lentement que HCR** (29 tours contre 22). Comme prévu,
   il attend une majorité de 70 % dans sa mémoire avant de changer, donc il bouge moins souvent.

- **La plus rapide :** HCR (22 tours en moyenne), puis MAJORITÉ (26) et SEUIL (29).
- **La plus sûre :** HCR, MAJORITÉ, SEUIL et IMITATION_PROBA convergent dans 100 % des parties,
  mais HCR a le pire cas le plus court (47 tours) : c'est la plus fiable.
  IMITATION et WSLS ne convergent jamais.

**Conclusion :** pour qu'une convention apparaisse, il ne suffit pas d'imiter les autres. Il faut que
les agents **ne changent pas tous en même temps de façon symétrique** (sinon ils échangent leurs couleurs),
et la **mémoire** aide beaucoup : elle permet de suivre la tendance de la majorité plutôt que le hasard
d'une seule rencontre. HCR, qui suit la majorité récente, reste la meilleure règle.
 
## Étape 3 – Modifications du jeu

Je garde le même protocole (N = 100, m = 10, 1 000 tours, graines 0 à 199) et je teste les deux règles
du cours, HCR et MAJORITÉ. Je ne change qu'un élément du jeu à la fois, et je compare avec l'étape 1.

### Modification 1 : agents têtus

**Ce que ça change :** 5 % des agents (5 sur 100) ne changent jamais de couleur. Je teste deux cas :
5 têtus tous ROUGES, puis 5 têtus de couleur tirée au hasard.

**Pourquoi ce choix :** dans un vrai système multi-agents, certains agents ne suivent pas la règle commune
(agents bloqués, anciens programmes, agents qui ont un intérêt à ne pas changer). Je veux savoir si une
petite minorité qui ne bouge pas peut imposer sa convention, ou empêcher toute convention.

**Prédiction (écrite AVANT de lancer) :**
- **5 têtus rouges :**
  - Le rouge devrait gagner beaucoup plus souvent qu'à l'étape 1 (50 %), parce que les têtus rouges
    sont toujours là et poussent le rouge dans la mémoire de tout le monde.
  - Mais une convention **bleue** devient impossible : les 5 têtus restent rouges pour toujours.
    Quand le bleu est majoritaire au départ, les agents normaux devraient quand même passer au bleu
    (5 % de rouge, c'est trop peu pour gagner une majorité dans une mémoire de 10), et la partie
    devrait rester bloquée à 95 % de bleu sans jamais converger.
  - Je prévois donc environ **50 % de parties qui convergent**, et toujours vers le rouge.
- **5 têtus de couleur au hasard :** il y a presque toujours des têtus des deux couleurs.
  « Tous la même couleur » devient impossible : **0 % de convergence**, mais la population devrait
  quand même se ranger presque entièrement d'un côté.
- **HCR contre MAJORITÉ :** même comportement pour les deux, car les deux suivent la majorité.

**Commande :**
```bash
python3 main.py --regles HCR MAJORITE --tetus 0.05
python3 main.py --regles HCR MAJORITE --tetus 0.05 --couleur-tetus hasard
python3 main.py --regles HCR MAJORITE --tetus 0.05 --courbes 5 --graines 5 --tag tetus
```
Paramètres : N = 100, m = 10, 1 000 tours maximum, graines 0 à 199, 5 têtus.

**Résultat :**

![Têtus rouges](captures/tetus_rouges.png)
![Têtus au hasard](captures/tetus_hasard.png)
![Courbes têtus rouges](captures/tetus_courbes.png)

| Cas | Règle | Converge | Tours moyens | Rouge gagne | Majoritaire fin |
|---|---|---|---|---|---|
| Étape 1 (sans têtus) | HCR | 100 % | 22,1 | 50 % | 100 % |
| 5 têtus rouges | HCR | 91 % | 18,4 | **100 %** | 99,6 % |
| 5 têtus rouges | MAJORITÉ | 90,5 % | 20,9 | **100 %** | 99,5 % |
| 5 têtus au hasard | HCR et MAJORITÉ | **3,5 %** | 18–20 | – | 97,9 % |

**Ce que j'avais bien prédit :**
- Avec des têtus rouges, toutes les parties qui convergent finissent **rouges** (100 %, contre 50 % à l'étape 1).
- Une convention bleue est impossible : les parties qui ne convergent pas restent bloquées avec
  une population presque entièrement bleue (sauf les 5 têtus rouges).
- Avec des têtus au hasard, presque aucune partie ne converge (3,5 %), mais la population se range
  quand même presque entièrement d'un côté (97,9 % portent la couleur majoritaire à la fin).
- HCR et MAJORITÉ se comportent de la même façon.

**Ce que j'avais mal prédit :**
- Je pensais que seulement **50 %** des parties convergeraient avec les têtus rouges (celles où le rouge
  part majoritaire). En réalité, **91 %** convergent vers le rouge. **5 têtus suffisent à faire basculer
  la plupart des parties où le bleu était légèrement majoritaire au départ.** La majorité initiale ne gagne
  plus que dans 80 % des cas, contre 95 % à l'étape 1.
- Explication : au début, la population est très partagée (environ 50/50). Les 5 têtus ajoutent un petit
  avantage permanent au rouge, au moment où tout se décide, et l'effet boule de neige fait le reste.
  Sur les courbes, même la graine 3, qui part avec 49 % de rouge, finit entièrement rouge.
  Le bleu ne gagne que quand il part avec une avance nette (environ 9 % des parties).
- La convergence est aussi **plus rapide** (18 tours contre 22 avec HCR) : les têtus « poussent »
  toujours dans le même sens.
- Avec des têtus au hasard, les 3,5 % de parties qui convergent sont celles où les 5 têtus ont tiré
  la même couleur. C'est rare : 2 chances sur 32 (environ 6 %), et il faut en plus que la population
  aille de leur côté.

**Ce que j'en retiens :** une toute petite minorité qui ne change jamais peut **imposer sa convention**
à toute la population, à condition d'agir au début, quand la population hésite encore. Et des minorités
têtues opposées empêchent toute convention parfaite.


### Modification 2 : voisinage

**Ce que ça change :** les 100 agents sont placés sur une grille 10 × 10. Chacun ne rencontre plus
n'importe qui au hasard, mais seulement un de ses voisins (haut, bas, gauche, droite).

**Pourquoi ce choix :** dans la réalité, on ne rencontre pas toute la population, seulement son entourage.
C'est encore plus « sans vue globale » que le jeu de base. Je veux savoir si une convention globale
peut apparaître quand l'information ne circule que de proche en proche.

**Prédiction (écrite AVANT de lancer) :**
- La convergence devrait être **plus lente** qu'à l'étape 1 : une couleur doit se propager de voisin
  en voisin à travers toute la grille, au lieu de se répandre d'un coup.
- Des **zones** rouges et des zones bleues devraient se former. À la frontière entre deux zones,
  un agent voit à peu près autant de rouge que de bleu et garde sa couleur (règle d'égalité) :
  les frontières pourraient se figer, et certaines parties **ne plus converger du tout**.
- Je prévois donc **moins de 100 % de convergence** et beaucoup plus de tours.
- La couleur majoritaire au départ devrait moins souvent gagner, car ce qui compte, c'est la couleur
  majoritaire **dans chaque quartier**, pas dans toute la population.

**Commande :**
```bash
python3 main.py --regles HCR MAJORITE --voisinage
python3 main.py --regles HCR MAJORITE --voisinage --courbes 5 --graines 5 --tag voisinage
python3 grille.py --regle MAJORITE --graine 0 --tours 0 100 1000
python3 grille.py --regle HCR --graine 2 --tours 100 1000
```
Paramètres : N = 100 sur une grille 10 × 10, m = 10, 1 000 tours maximum, graines 0 à 199.

**Résultat :**

![Voisinage](captures/voisinage.png)
![Courbes voisinage](captures/voisinage_courbes.png)
![Grille MAJORITÉ](captures/grille_majorite.png)
![Grille HCR](captures/grille_hcr.png)

| Règle | Converge (étape 1 → voisinage) | Tours moyens (étape 1 → voisinage) | Majoritaire fin |
|---|---|---|---|
| HCR | 100 % → **76 %** | 22 → **348** | 91,1 % |
| MAJORITÉ | 100 % → **1,5 %** | 26 → 315 | **66,2 %** |

**Ce que j'avais bien prédit :**
- La convergence est **beaucoup plus lente** : 348 tours en moyenne avec HCR, contre 22 à l'étape 1
  (16 fois plus). Une couleur doit se propager de voisin en voisin.
- Des **zones** se forment : sur la grille, on voit un bloc rouge et un bloc bleu.
- Moins de parties convergent.

**Ce que j'avais mal prédit :**
- Je n'avais pas prévu une telle **différence entre HCR et MAJORITÉ**.
- **MAJORITÉ se fige** : seulement 1,5 % des parties convergent. Sur la grille de la graine 0, le tour 100
  et le tour 1000 sont presque identiques (68 % de rouge). Sur les courbes, toutes les parties deviennent
  plates. Explication : MAJORITÉ compte **tout son historique**. Un agent au milieu d'une zone a vu des
  centaines de fois sa couleur. Même s'il se retrouve à la frontière, il faudrait des centaines de rencontres
  contraires pour le faire changer. Les zones deviennent permanentes.
- **HCR finit souvent par converger** (76 %) : comme elle ne retient que les 10 dernières rencontres, un agent
  à la frontière peut changer d'avis. La frontière bouge au hasard (grille de la graine 2 entre le tour 100
  et le tour 1000), jusqu'à ce qu'une couleur envahisse tout.

**Ce que j'en retiens :** quand l'information ne circule que localement, des **conventions locales**
apparaissent (une par zone). Pour arriver à une convention globale, il faut que les agents puissent
**oublier** : une mémoire trop longue fige les zones. La meilleure règle dépend donc de la structure
des rencontres. MAJORITÉ marchait presque aussi bien que HCR à l'étape 1, mais elle échoue presque
toujours sur une grille.

## Impasses
1. **Repartir de zéro.** J'ai d'abord récupéré un code complet généré d'un coup, puis je me suis perdu
   (branche git en trop, code pas compris, ancien code poussé par erreur). J'ai supprimé cette première
   version et reconstruit le code étape par étape (agent, règles, jeu, expériences) pour le comprendre.
2. **IMITATION et WSLS ne convergent jamais.** Ce n'était pas un bug : quand un rouge et un bleu changent
   en même temps, ils échangent leurs couleurs, donc la part de rouge ne bouge jamais. J'ai ajouté
   IMITATION_PROBA (copier une fois sur deux seulement) pour casser cet échange.
3. **Environnement Python perdu.** Mon venv avait disparu (matplotlib introuvable, et `pip` refusait
   d'installer sur le Python du système) : je l'ai recréé (`python3 -m venv venv`) et j'ai réinstallé matplotlib.

## Conclusion

1. **Une convention apparaît sans chef**, à condition que les agents suivent la majorité de ce qu'ils voient
   (HCR, MAJORITÉ, SEUIL). Aucune couleur n'est favorisée : c'est le hasard du départ qui décide, puis
   l'effet boule de neige.
2. **Imiter ne suffit pas** : si deux agents différents changent en même temps de façon symétrique
   (IMITATION, WSLS), ils échangent leurs couleurs et rien ne bouge.
3. **Une petite minorité têtue peut imposer sa convention** (5 % de têtus rouges font gagner le rouge
   dans 91 % des parties), et des minorités opposées empêchent toute convention parfaite.
4. **La structure des rencontres change tout** : sur une grille, des zones se forment. Une mémoire longue
   (MAJORITÉ) les fige, une mémoire courte (HCR) permet encore une convention globale.
5. **Lien avec les systèmes multi-agents** : le comportement global émerge des interactions locales,
   sans vue d'ensemble. Le choix de la règle et de qui rencontre qui compte autant que les agents eux-mêmes.

## Utilisation de l'IA
Le code et une partie de la rédaction de ce journal ont été faits avec l'aide d'une IA générative.
J'ai reconstruit le code étape par étape, relu, testé, vérifié des cas à la main,
et lancé moi-même toutes les expériences.
 
 
## Vérification à la main
- **Mémoire de l'agent :** un agent BLEU avec une mémoire de 2 voit R, R, B. À la fin, sa mémoire contient
  R, B (le premier R est sorti), mais son compte garde R = 2, B = 1. Son dernier gain vaut 1.

  ![agent](captures/agent.png)

- **HCR et MAJORITÉ ne décident pas pareil :** un agent ROUGE avec une mémoire de 3 voit
  R, R, R, R, R, B, B, R. Sa mémoire contient B, B, R, mais son compte vaut R = 6, B = 2.
  HCR ne regarde que la mémoire (2 B contre 1 R) : il passe BLEU.
  MAJORITÉ regarde tout le compte (6 R contre 2 B) : il reste ROUGE.
- **Égalité :** un agent BLEU qui a vu R et B garde sa couleur, avec les deux règles.

  ![règles](captures/regles.png)

- **Les paires :** avec 6 agents, chaque agent apparaît exactement une fois dans les paires.
- **Une première partie (graine 0, N = 100, m = 10) :** on part de 52 % de rouge, et le rouge l'emporte :
  au tour 24 avec HCR, au tour 31 avec MAJORITÉ.
  Les 10 premiers tours sont identiques pour les deux règles : tant qu'un agent a vu moins de 10 couleurs,
  sa mémoire et son compte contiennent la même chose. MAJORITÉ avance par paliers, car après un nombre
  pair de rencontres, beaucoup d'agents sont à égalité et gardent leur couleur.

  ![partie](captures/partie.png)