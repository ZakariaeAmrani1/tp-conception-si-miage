"""Point d'entrée du programme : mode interactif (REPL) et mode fichier."""

import sys

from src.interpreteur import execute, split_line
from src.modele import Offre


def _is_exit(mots):
    return len(mots) == 1 and mots[0].upper() == "EXIT"


def run_repl(offre):
    """Boucle interactive de lecture et d'exécution des commandes."""
    print("Tapez une commande (tapez 'help' pour voir les commandes, 'EXIT' pour quitter).")
    while True:
        try:
            ligne = input("> ")
        except (EOFError, KeyboardInterrupt):
            print()
            break

        mots = split_line(ligne)
        if not mots:
            continue
        if _is_exit(mots):
            break

        resultat = execute(offre, mots)
        if resultat is not None:
            print(resultat)


def run_file(offre, filepath):
    """Exécute les commandes contenues dans un fichier texte ligne par ligne."""
    try:
        with open(filepath, "r", encoding="utf-8") as fichier:
            lignes = fichier.readlines()
    except OSError:
        print("ERREUR : fichier introuvable")
        return 1

    for num, ligne in enumerate(lignes, start=1):
        mots = split_line(ligne)
        if not mots:
            continue
        if _is_exit(mots):
            break

        resultat = execute(offre, mots)
        if resultat is None:
            continue
        if resultat.startswith("ERREUR : "):
            detail = resultat[len("ERREUR : "):]
            print(f"ERREUR : ligne {num} : {detail}")
        else:
            print(resultat)

    return 0


def main(argv=None):
    """Point d'entrée principal."""
    args = sys.argv[1:] if argv is None else argv
    offre = Offre()

    if args:
        return run_file(offre, args[0])

    run_repl(offre)
    return 0


if __name__ == "__main__":
    sys.exit(main())
