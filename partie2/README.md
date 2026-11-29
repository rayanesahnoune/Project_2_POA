# Projet 2 (partie 2) – Sujet B : le jeu du tee-shirt

Python 3. Le graphique `--courbes` utilise `matplotlib` :
```bash
python3 -m venv venv && source venv/bin/activate && python3 -m pip install matplotlib
```

## Fichiers
- `agent.py` : un agent (couleur, mémoire des m dernières couleurs vues, compte total, gain, têtu)
- `regles.py` : les règles de mise à jour (HCR, MAJORITE, IMITATION, IMITATION_PROBA, WSLS, SEUIL)
- `jeu.py` : population, paires au hasard ou par voisinage, un tour, une partie
- `experiences.py` : une partie par graine, puis le résumé des mesures
- `main.py` : lance les expériences, affiche le tableau, trace les courbes dans `resultats/`
- `grille.py` : affiche la grille 10 × 10 en texte (voisinage)
- `journal.md` : journal de bord de la partie 2

## Paramètres par défaut
N = 100 agents, mémoire m = 10, 1 000 tours maximum, graines 0 à 199
(les mêmes graines pour toutes les règles).

## Étape 1 – règles du cours
```bash
python3 main.py --regles HCR MAJORITE
python3 main.py --regles HCR MAJORITE --courbes 5 --graines 5
```

## Étape 2 – nouvelles règles
```bash
python3 main.py --regles HCR MAJORITE IMITATION IMITATION_PROBA WSLS SEUIL
python3 main.py --regles IMITATION WSLS IMITATION_PROBA SEUIL --courbes 3 --graines 3 --max-tours 300
```

## Étape 3 – modifications
Têtus (5 % de têtus rouges, puis de couleur tirée au hasard) :
```bash
python3 main.py --regles HCR MAJORITE --tetus 0.05
python3 main.py --regles HCR MAJORITE --tetus 0.05 --couleur-tetus hasard
python3 main.py --regles HCR MAJORITE --tetus 0.05 --courbes 5 --graines 5 --tag tetus
```
Voisinage (grille 10 × 10) :
```bash
python3 main.py --regles HCR MAJORITE --voisinage
python3 main.py --regles HCR MAJORITE --voisinage --courbes 5 --graines 5 --tag voisinage
python3 grille.py --regle MAJORITE --graine 0 --tours 0 100 1000
python3 grille.py --regle HCR --graine 2 --tours 100 1000
```

## Options de main.py
`--regles`, `--n`, `--memoire`, `--max-tours`, `--graines`, `--graine-depart`,
`--tetus`, `--couleur-tetus`, `--voisinage`, `--courbes`, `--tag`, `--out`.
Mêmes paramètres et mêmes graines => mêmes résultats.
