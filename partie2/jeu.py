"""Le jeu : créer la population, former les paires, jouer un tour, jouer une partie complète."""

import math
import random

from agent import Agent, ROUGE, BLEU
from regles import REGLES


def creer_population(n, memoire, rng, tetus=0.0, couleur_tetus=ROUGE):
    """n agents ; chacun porte une couleur tirée au hasard (1 chance sur 2).
    Étape 3 : une part `tetus` des agents sont têtus. Leur couleur est `couleur_tetus`
    ("R" ou "B"), ou reste celle tirée au hasard si couleur_tetus vaut "hasard"."""
    n_tetus = round(tetus * n)
    agents = []
    for i in range(n):
        couleur = rng.choice([ROUGE, BLEU])
        tetu = i < n_tetus
        if tetu and couleur_tetus in (ROUGE, BLEU):
            couleur = couleur_tetus
        agents.append(Agent(i, couleur, memoire, random.Random(rng.random()), tetu))
    if n_tetus > 0:
        rng.shuffle(agents)    # les têtus ne sont pas tous au même endroit (utile pour la grille)
    return agents


def paires_au_hasard(agents, rng):
    """Mélange la population, puis forme des paires : (1er, 2e), (3e, 4e)...
    Si n est impair, le dernier ne joue pas ce tour."""
    ordre = agents[:]          # copie, pour ne pas changer l'ordre de la vraie liste
    rng.shuffle(ordre)
    return [(ordre[k], ordre[k + 1]) for k in range(0, len(ordre) - 1, 2)]


def voisins(index, cote):
    """Étape 3 : numéros des voisins (haut, bas, gauche, droite) de la case `index`
    sur une grille cote × cote. Les bords ne se rejoignent pas : un coin a 2 voisins."""
    ligne, col = divmod(index, cote)
    resultat = []
    for dl, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        l, c = ligne + dl, col + dc
        if 0 <= l < cote and 0 <= c < cote:
            resultat.append(l * cote + c)
    return resultat


def paires_voisinage(agents, rng):
    """Étape 3 : l'agent numéro k est sur la case k de la grille. Dans un ordre au hasard,
    chaque agent encore libre est apparié à un voisin libre tiré au hasard.
    Un agent qui n'a plus de voisin libre ne joue pas ce tour."""
    cote = math.isqrt(len(agents))
    libre = [True] * len(agents)
    ordre = list(range(len(agents)))
    rng.shuffle(ordre)
    paires = []
    for i in ordre:
        if not libre[i]:
            continue
        candidats = [j for j in voisins(i, cote) if libre[j]]
        if not candidats:
            continue
        j = rng.choice(candidats)
        libre[i] = libre[j] = False
        paires.append((agents[i], agents[j]))
    return paires


def jouer_tour(agents, regle, rng, voisinage=False):
    """Un tour : 1) tout le monde observe son partenaire, 2) puis tout le monde change."""
    if voisinage:
        paires = paires_voisinage(agents, rng)
    else:
        paires = paires_au_hasard(agents, rng)

    # 1) Observation : on lit les deux couleurs AVANT que quiconque ne change.
    for a, b in paires:
        couleur_a, couleur_b = a.couleur, b.couleur
        a.observer(couleur_b)
        b.observer(couleur_a)

    # 2) Mise à jour : chaque agent qui a joué applique sa règle, sauf les têtus.
    joueurs = [agent for paire in paires for agent in paire]
    for agent in joueurs:
        if not agent.tetu:
            agent.couleur = regle(agent)


def part_rouge(agents):
    """Part de rouge dans la population. Sert seulement à MESURER, jamais à décider."""
    return sum(1 for a in agents if a.couleur == ROUGE) / len(agents)


def jouer_partie(nom_regle, n, memoire, max_tours, graine, garder_courbe=False,
                 tetus=0.0, couleur_tetus=ROUGE, voisinage=False):
    """Joue jusqu'à ce que tous portent la même couleur, ou jusqu'à max_tours.
    Renvoie : tours (None si pas de convergence), couleur gagnante,
    part de rouge au départ et à la fin, et la courbe si demandée."""
    if voisinage and math.isqrt(n) ** 2 != n:
        raise ValueError("Avec le voisinage, N doit être un carré (100 = grille 10 × 10)")
    rng = random.Random(graine)
    regle = REGLES[nom_regle]
    agents = creer_population(n, memoire, rng, tetus, couleur_tetus)
    rouge_debut = part_rouge(agents)
    courbe = [rouge_debut]

    for t in range(1, max_tours + 1):
        jouer_tour(agents, regle, rng, voisinage)
        p = part_rouge(agents)
        if garder_courbe:
            courbe.append(p)
        if p == 0.0 or p == 1.0:                 # tout le monde a la même couleur
            gagnante = ROUGE if p == 1.0 else BLEU
            return {"tours": t, "gagnante": gagnante,
                    "rouge_debut": rouge_debut, "rouge_fin": p, "courbe": courbe}

    return {"tours": None, "gagnante": None,
            "rouge_debut": rouge_debut, "rouge_fin": part_rouge(agents), "courbe": courbe}
