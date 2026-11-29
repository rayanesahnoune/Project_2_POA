"""Règles de mise à jour : quelle couleur l'agent porte-t-il au prochain tour ?
Chaque règle est une fonction regle(agent) -> nouvelle couleur.
En cas d'égalité, l'agent garde sa couleur (aucune couleur n'est favorisée)."""

from agent import AUTRE


def majorite(agent):
    """MAJORITÉ SIMPLE (CM5) : change si, depuis le début, il a vu plus souvent
    l'autre couleur que la sienne. Utilise le COMPTE (tout l'historique)."""
    moi = agent.couleur
    autre = AUTRE[moi]
    if agent.compte[autre] > agent.compte[moi]:
        return autre
    return moi


def hcr(agent):
    """HCR, plus forte récompense cumulée (CM5) : sur ses m dernières rencontres,
    calcule ce que chaque couleur lui AURAIT rapporté, et prend la meilleure.
    Utilise la MÉMOIRE (les m dernières couleurs vues)."""
    moi = agent.couleur
    autre = AUTRE[moi]
    score_moi = sum(agent.gain(moi, vue) for vue in agent.memoire)
    score_autre = sum(agent.gain(autre, vue) for vue in agent.memoire)
    if score_autre > score_moi:
        return autre
    return moi


# ---------------- Étape 2 : règles absentes du cours ----------------

def imitation(agent):
    """IMITATION : prend la couleur de son dernier partenaire."""
    return agent.dernier_partenaire


def imitation_proba(agent):
    """IMITATION HÉSITANTE (modèle de l'électeur, « voter model ») :
    si le dernier partenaire portait l'autre couleur, l'agent la copie
    une fois sur deux seulement ; sinon il garde la sienne."""
    if agent.dernier_partenaire != agent.couleur and agent.rng.random() < 0.5:
        return agent.dernier_partenaire
    return agent.couleur


def wsls(agent):
    """GAGNER-RESTER / PERDRE-CHANGER (comme PAVLOV en partie 1) :
    s'il a gagné au dernier tour il garde sa couleur, sinon il change."""
    if agent.dernier_gain == 1:
        return agent.couleur
    return AUTRE[agent.couleur]


def seuil(agent):
    """SEUIL : change seulement si au moins 70 % de sa mémoire récente
    est de l'autre couleur (plus prudent que HCR, qui change dès 51 %)."""
    autre = AUTRE[agent.couleur]
    part_autre = sum(1 for vue in agent.memoire if vue == autre) / len(agent.memoire)
    if part_autre >= 0.7:
        return autre
    return agent.couleur


REGLES = {
    "MAJORITE": majorite,
    "HCR": hcr,
    "IMITATION": imitation,
    "IMITATION_PROBA": imitation_proba,
    "WSLS": wsls,
    "SEUIL": seuil,
}
