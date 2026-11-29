"""Lance une partie par graine, puis résume les résultats."""

import statistics

from agent import ROUGE
from jeu import jouer_partie


def experience(nom_regle, n, memoire, max_tours, graines, **options):
    """Une partie par graine. On utilise les MÊMES graines pour toutes les règles,
    pour que la comparaison soit juste. `options` : tetus, couleur_tetus, voisinage (étape 3)."""
    return [jouer_partie(nom_regle, n, memoire, max_tours, g, **options) for g in graines]


def resume(resultats):
    """Les mesures demandées par le sujet."""
    converges = [r for r in resultats if r["tours"] is not None]
    tours = [r["tours"] for r in converges]
    rouge_gagne = [r for r in converges if r["gagnante"] == ROUGE]
    # La couleur gagnante est-elle celle qui était majoritaire au départ ?
    # (on ignore les parties qui partent à exactement 50 %)
    avec_majorite = [r for r in converges if r["rouge_debut"] != 0.5]
    majorite_gagne = [r for r in avec_majorite
                      if (r["rouge_debut"] > 0.5) == (r["gagnante"] == ROUGE)]
    return {
        "converge_pct": 100 * len(converges) / len(resultats),
        "tours_moyen": statistics.mean(tours) if tours else None,
        "tours_median": statistics.median(tours) if tours else None,
        "tours_max": max(tours) if tours else None,
        "rouge_gagne_pct": 100 * len(rouge_gagne) / len(converges) if converges else None,
        "majorite_initiale_gagne_pct": (100 * len(majorite_gagne) / len(avec_majorite)
                                        if avec_majorite else None),
        # Étape 3 : même sans convergence complète, quelle part de la population
        # porte la couleur majoritaire à la fin ? (100 % = convergence)
        "majoritaire_fin_pct": 100 * statistics.mean(max(r["rouge_fin"], 1 - r["rouge_fin"])
                                                     for r in resultats),
    }
