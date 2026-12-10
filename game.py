import pyxel

# Configuration

TILE = 16
COLUMNS = 10
LINES = 8
HUD = 24
DELAY = 90

FILES = ["levels/level1.txt", "levels/level2.txt", "levels/level3.txt"]

BLACK = 0
BROWN = 4
WHITE = 7
YELLOW = 10
GREEN = 11
BLUE = 12
GREY = 13

DIRECTIONS = {
    pyxel.KEY_UP: (0, -1),
    pyxel.KEY_DOWN: (0, 1),
    pyxel.KEY_LEFT: (-1, 0),
    pyxel.KEY_RIGHT: (1, 0),
}

# État du jeu

game = {"state": "game", "level": None, "index": 0, "start": 0}

# Chargement du niveau


def load_level(file):
    walls = set()
    boxes = set()
    targets = set()
    player = None

    with open(file, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

        for y, line in enumerate(lines):
            for x, col in enumerate(line):
                if col == "#":
                    walls.add((x, y))
                if col in "$*":
                    boxes.add((x, y))
                if col in ".*+":
                    targets.add((x, y))
                if col in "@+":
                    player = (x, y)

    return {
        "walls": walls,
        "boxes": boxes,
        "targets": targets,
        "player": player,
        "count": 0,
    }


def start_level(i):
    game["index"] = i
    game["level"] = load_level(FILES[i])
    game["state"] = "game"


# Déplacements


def move(n, dx, dy):
    x, y = n["player"]
    tile = (x + dx, y + dy)

    if tile in n["walls"]:
        return

    if tile in n["boxes"]:
        behind = ((x + (dx * 2)), (y + (dy * 2)))

        if behind in n["walls"] or behind in n["boxes"]:
            return

        n["boxes"].remove(tile)
        n["boxes"].add(behind)

    n["player"] = tile
    n["count"] += 1


def level_win(n):
    return all(target in n["boxes"] for target in n["targets"])


# Update


def update():
    if pyxel.btnp(pyxel.KEY_ESCAPE):
        pyxel.quit()

    if game["state"] == "end":
        return

    if pyxel.btnp(pyxel.KEY_R):
        start_level(game["index"])

    elif game["state"] == "game":
        update_game()

    elif game["state"] == "victory":
        update_victory()


def update_game():
    for key, (dx, dy) in DIRECTIONS.items():
        if pyxel.btnp(key):
            move(game["level"], dx, dy)
            break

    if level_win(game["level"]):
        game["state"] = "victory"
        game["start"] = pyxel.frame_count


def update_victory():
    wait = pyxel.frame_count - (game["start"])

    if wait > DELAY or pyxel.btnp(pyxel.KEY_SPACE):
        if game["index"] + 1 < len(FILES):
            start_level(game["index"] + 1)

        else:
            game["state"] = "end"


# Draw


def draw():
    pyxel.cls(BLACK)

    if game["state"] == "end":
        draw_end()

    else:
        draw_level(game["level"])
        draw_hud()

        if game["state"] == "victory":
            draw_victory()


def draw_level(n):
    for x, y in n["walls"]:
        pyxel.rect((x * TILE), (y * TILE), TILE, TILE, GREY)

    for x, y in n["targets"]:
        pyxel.rect(((x * TILE) + 5), ((y * TILE) + 5), 6, 6, YELLOW)

    for x, y in n["boxes"]:
        if (x, y) in n["targets"]:
            pyxel.rect(((x * TILE) + 2), ((y * TILE) + 2), 12, 12, GREEN)
        else:
            pyxel.rect(((x * TILE) + 2), ((y * TILE) + 2), 12, 12, BROWN)

    x, y = n["player"]
    pyxel.circ(((x * TILE) + 8), ((y * TILE) + 8), 6, BLUE)


def draw_hud():
    y = (LINES * TILE) + 4
    level_number = game["index"] + 1
    count = game["level"]["count"]

    pyxel.text(2, y, f"Niveau : {level_number}/{len(FILES)} | Coups : {count}", WHITE)
    pyxel.text(2, y + 10, "<- -> | (R)eset | Echap", WHITE)


def draw_victory():
    pyxel.rect(0, 0, (COLUMNS * TILE), (LINES * TILE), BLACK)
    pyxel.text(48, 48, "NIVEAU REUSSI !", YELLOW)
    pyxel.text(48, 64, "Espace : suivant", WHITE)


def draw_end():
    pyxel.text(32, 48, "BRAVO !", YELLOW)
    pyxel.text(32, 64, "Tous les niveaux sont finis", WHITE)
    pyxel.text(32, 80, "Echap pour quitter", GREY)


pyxel.init(width=(COLUMNS * TILE), height=(LINES * TILE) + HUD, title="PyxelPush")
start_level(0)
pyxel.run(update, draw)
