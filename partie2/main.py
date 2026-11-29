"""Lance les expériences du jeu du tee-shirt.

Exemple : python3 main.py --regles HCR MAJORITE
"""

import argparse
import os

from experiences import experience, resume
from jeu import jouer_partie
from regles import REGLES


def fmt(x):
    return "-" if x is None else f"{x:.1f}"


def main():
    p = argparse.ArgumentParser(description="Jeu du tee-shirt : émergence d'une convention")
    p.add_argument("--regles", nargs="+", default=["HCR", "MAJORITE"], choices=sorted(REGLES))
    p.add_argument("--n", type=int, default=100, help="taille de la population")
    p.add_argument("--memoire", type=int, default=10, help="longueur de la mémoire m")
    p.add_argument("--max-tours", type=int, default=1000)
    p.add_argument("--graines", type=int, default=200, help="nombre de parties (une par graine)")
    p.add_argument("--graine-depart", type=int, default=0, help="première graine")
    p.add_argument("--tetus", type=float, default=0.0, help="étape 3 : part d'agents têtus (ex : 0.05)")
    p.add_argument("--couleur-tetus", default="R", choices=["R", "B", "hasard"])
    p.add_argument("--voisinage", action="store_true", help="étape 3 : agents sur une grille (N carré)")
    p.add_argument("--tag", default="", help="suffixe pour le nom du graphique")
    p.add_argument("--courbes", type=int, default=0, help="tracer la part de rouge pour les K premières graines")
    p.add_argument("--out", default="resultats")
    args = p.parse_args()

    graines = list(range(args.graine_depart, args.graine_depart + args.graines))
    options = {"tetus": args.tetus, "couleur_tetus": args.couleur_tetus, "voisinage": args.voisinage}
    print(f"N={args.n}  mémoire={args.memoire}  max_tours={args.max_tours}  "
          f"graines {graines[0]} à {graines[-1]}  têtus={args.tetus} ({args.couleur_tetus})  "
          f"voisinage={args.voisinage}")
    print(f"\n{'Règle':<17}{'converge':>10}{'tours moy':>11}{'médiane':>9}{'max':>6}"
          f"{'rouge gagne':>13}{'majorité initiale gagne':>25}{'majoritaire fin':>17}")
    for nom in args.regles:
        r = resume(experience(nom, args.n, args.memoire, args.max_tours, graines, **options))
        print(f"{nom:<17}{fmt(r['converge_pct']):>9}%{fmt(r['tours_moyen']):>11}"
              f"{fmt(r['tours_median']):>9}{fmt(r['tours_max']):>6}"
              f"{fmt(r['rouge_gagne_pct']):>12}%{fmt(r['majorite_initiale_gagne_pct']):>24}%"
              f"{fmt(r['majoritaire_fin_pct']):>16}%")

    if args.courbes:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, axes = plt.subplots(1, len(args.regles), figsize=(5 * len(args.regles), 4),
                                 squeeze=False, sharey=True)
        for ax, nom in zip(axes[0], args.regles):
            for g in graines[:args.courbes]:
                res = jouer_partie(nom, args.n, args.memoire, args.max_tours, g,
                                   garder_courbe=True, **options)
                ax.plot([100 * x for x in res["courbe"]], label=f"graine {g}")
            ax.set_title(nom)
            ax.set_xlabel("Tour")
            ax.grid(alpha=0.3)
        axes[0][0].set_ylabel("Part de rouge (%)")
        axes[0][-1].legend(fontsize=7)
        os.makedirs(args.out, exist_ok=True)
        nom_png = "_".join(args.regles) + (f"_{args.tag}" if args.tag else "") + "_courbes.png"
        png = os.path.join(args.out, nom_png)
        fig.savefig(png, dpi=110, bbox_inches="tight")
        print(f"\nGraphique : {png}")


if __name__ == "__main__":
    main()
