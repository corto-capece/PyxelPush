# PyxelPush

## Présentation du projet

PyxelPush est un mini-jeu inspiré de Sokoban, un jeu de puzzle japonais dans lequel le joueur doit déplacer des caisses sur des cibles afin de compléter chaque niveau.

Le jeu est développé en Python à l'aide de la bibliothèque Pyxel.

## Installation

### Prérequis

- Python 3
- Pip
- Git (pour cloner le dossier, vous pouvez également le téléchargez en ZIP directement sur GitHub)

### Installer Pyxel

```bash
pip install -U pyxel
```

### Récupérer le projet

https://github.com/corto-capece/PyxelPush.git

## Lancer le jeu

Depuis le répertoire du projet, exécutez :

```bash
pyxel run game.py
```

## Commandes

| Touche | Action |
|---|---|
| Touches fléchées | Déplacer le joueur |
| R | Réinitialiser le niveau en cours |
| Espace | Passer au niveau suivant pendant l'écran de victoire |
| Échap | Quitter le jeu |

## Représentation des niveaux

Les niveaux sont stockés dans des fichiers .txt qui utilisent la syntaxe de représentation standard de la communauté Sokoban.

Chaque caractère correspond à un élément du jeu :

| Symbole | Signification |
|:---:|---|
| # | Mur |
|   (espace) | Sol |
| . | Cible |
| $ | Caisse |
| * | Caisse sur une cible |
| @ | Joueur |
| + | Joueur sur une cible |
