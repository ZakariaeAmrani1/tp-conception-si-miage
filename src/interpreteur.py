"""Interpréteur de commandes : découpe une ligne et exécute la commande."""

from src.commandes import create_degree, display_types, select_degree, select_year
from src.validation import CommandError

FUTURE_COMMANDS = {
    ("CREATE", "UE"),
    ("CREATE", "TEACHER"),
    ("EDIT", "DEGREE"),
    ("EDIT", "UE"),
    ("DELETE", "UE"),
    ("DISPLAY", "GRAPH"),
    ("TRACE", "GRAPH"),
}

FUTURE_FIRST_WORDS = {"ASSIGN", "GET"}

HELP_TEXT = (
    "Commandes disponibles :\n"
    "  CREATE DEGREE <nom> <type> <max>  Crée un diplôme (LICENCEPRO, LICENCE, BUT, MASTER)\n"
    "  SELECT DEGREE <nom>               Sélectionne un diplôme (année remise à 1)\n"
    "  SELECT YEAR <année>               Sélectionne une année du diplôme courant\n"
    "  DISPLAY TYPES                     Affiche les types de diplôme disponibles\n"
    "  HELP                              Affiche cette aide\n"
    "  EXIT                              Quitte le programme"
)


def split_line(line):
    """Découpe une ligne en jetons en ignorant les commentaires '--'."""
    line = line.strip()
    if "--" in line:
        line = line.split("--", 1)[0].strip()
    if not line:
        return []
    return line.split()


def execute(offre, mots):
    """Exécute une commande découpée en jetons.

    Retourne None si la ligne est vide (ou commentaire), sinon une chaîne de résultat.
    Les CommandError sont interceptées ici pour garantir l'absence de trace d'exception (NF-03).
    """
    if not mots:
        return None

    cmd = mots[0].upper()
    sub = mots[1].upper() if len(mots) > 1 else ""

    if cmd == "HELP" and len(mots) == 1:
        return HELP_TEXT

    try:
        if (cmd, sub) == ("CREATE", "DEGREE"):
            return create_degree(offre, mots[2:])
        if (cmd, sub) == ("SELECT", "DEGREE"):
            return select_degree(offre, mots[2:])
        if (cmd, sub) == ("SELECT", "YEAR"):
            return select_year(offre, mots[2:])
        if (cmd, sub) == ("DISPLAY", "TYPES"):
            return display_types(offre, mots[2:])
    except CommandError as err:
        return f"ERREUR : {err}"

    if (cmd, sub) in FUTURE_COMMANDS or cmd in FUTURE_FIRST_WORDS:
        return "ERREUR : commande pas encore disponible"

    return "ERREUR : commande inconnue"
