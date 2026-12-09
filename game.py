import pyxel

# Configuration

BLOC = 16
COLONNES = 10
LIGNES = 8
HUD = 24
ATTENTE = 90

FICHIERS = ["levels/level1.txt", "levels/level2.txt", "levels/level3.txt"]

NOIR = 0
MARRON = 4
BLANC = 7
JAUNE = 10
VERT = 11
BLEU = 12
GRIS = 13

DIRECTIONS = {
    pyxel.KEY_UP: (0, -1),
    pyxel.KEY_DOWN: (0, 1),
    pyxel.KEY_LEFT: (-1, 0),
    pyxel.KEY_RIGHT: (1, 0),
}

# État du niveau

jeu = {"etat": "jeu", "index": 0, "niveau": None, "debut": 0}


# Chargement du niveau


def charger_niveau(chemin):
    murs = set()
    cibles = set()
    caisses = set()
    joueur = None

    with open(chemin, encoding="utf-8") as f:
        lignes = f.read().splitlines()

    for y, ligne in enumerate(lignes):
        for x, c in enumerate(ligne):
            if c == "#":
                murs.add((x, y))
            if c in ".*+":
                cibles.add((x, y))
            if c in "$*":
                caisses.add((x, y))
            if c in "@+":
                joueur = (x, y)

    return {
        "murs": murs,
        "cibles": cibles,
        "caisses": caisses,
        "joueur": joueur,
        "coups": 0,
    }


def lancer_niveau(i):
    jeu["index"] = i
    jeu["niveau"] = charger_niveau(FICHIERS[i])
    jeu["etat"] = "jeu"


# Déplacements


def deplacer(n, dx, dy):
    x, y = n["joueur"]
    case = (x + dx, y + dy)

    if case in n["murs"]:
        return

    if case in n["caisses"]:
        derriere = (x + (2 * dx), y + (2 * dy))
        if derriere in n["murs"] or derriere in n["caisses"]:
            return
        n["caisses"].remove(case)
        n["caisses"].add(derriere)

    n["joueur"] = case
    n["coups"] += 1


def niveau_gagne(n):
    return all(c in n["caisses"] for c in n["cibles"])


# Update


def update_jeu():
    for touche, (dx, dy) in DIRECTIONS.items():
        if pyxel.btnp(touche):
            deplacer(jeu["niveau"], dx, dy)

    if niveau_gagne(jeu["niveau"]):
        jeu["etat"] = "victoire"
        jeu["debut"] = pyxel.frame_count


def update_victoire():
    attente = pyxel.frame_count - jeu["debut"]
    if attente > ATTENTE or pyxel.btnp(pyxel.KEY_SPACE):
        if jeu["index"] + 1 < len(FICHIERS):
            lancer_niveau(jeu["index"] + 1)
        else:
            jeu["etat"] = "fin"


def update():
    if jeu["etat"] == "fin":
        return
    if pyxel.btnp(pyxel.KEY_R):
        lancer_niveau(jeu["index"])
    elif jeu["etat"] == "jeu":
        update_jeu()
    elif jeu["etat"] == "victoire":
        update_victoire()


# Draw


def draw():
    pass


pyxel.init(COLONNES * BLOC, LIGNES * BLOC + HUD, title="Pyxel Push")
pyxel.run(update, draw)
