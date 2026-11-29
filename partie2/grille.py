"""Étape 3 (voisinage) : affiche la grille 10 × 10 en texte à certains tours,
pour voir les zones de couleur se former. R = rouge, . = bleu.

Exemple : python3 grille.py --regle MAJORITE --graine 0 --tours 0 20 100 1000
"""

import argparse
import math
import random

from jeu import creer_population, jouer_tour, part_rouge
from regles import REGLES


def afficher(agents):
    cote = math.isqrt(len(agents))
    for ligne in range(cote):
        print("   " + " ".join("R" if agents[ligne * cote + c].couleur == "R" else "." for c in range(cote)))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--regle", default="HCR", choices=sorted(REGLES))
    p.add_argument("--graine", type=int, default=0)
    p.add_argument("--n", type=int, default=100)
    p.add_argument("--memoire", type=int, default=10)
    p.add_argument("--tours", type=int, nargs="+", default=[0, 20, 100, 1000],
                   help="tours auxquels on affiche la grille")
    args = p.parse_args()

    rng = random.Random(args.graine)
    regle = REGLES[args.regle]
    agents = creer_population(args.n, args.memoire, rng)
    for t in range(0, max(args.tours) + 1):
        if t > 0:
            jouer_tour(agents, regle, rng, voisinage=True)
        if t in args.tours:
            print(f"\n{args.regle}, graine {args.graine}, tour {t} : {round(100 * part_rouge(agents))} % de rouge")
            afficher(agents)


if __name__ == "__main__":
    main()
