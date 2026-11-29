"""Contrôles communs aux commandes (US-02).

Quand tout va bien, une fonction ne lève rien (ou renvoie la valeur convertie).
Sinon, elle lève CommandError avec un message en français, sans le préfixe « ERREUR : ».
"""

RESERVED_WORDS = {
    "ALL", "ASSIGN", "COVER", "COST", "CREATE", "DEGREE", "DELETE", "DISPLAY", "EDIT",
    "EXIT", "GET", "GRAPH", "HOURS", "SELECT", "TEACHER", "TOTAL", "TRACE", "UE", "YEAR",
}


class CommandError(Exception):
    """Saisie incorrecte ou règle métier violée. Le message est affiché à l'utilisateur."""


def check_arg_count(args, expected, syntax):
    """Vérifie que le nombre d'arguments est correct.
    Sinon : CommandError("nombre d'arguments incorrect pour <syntax>")"""
    if len(args) != expected:
        raise CommandError(f"nombre d'arguments incorrect pour {syntax}")


def parse_int(text):
    """Convertit un texte en entier.
    Sinon : CommandError("nombre entier attendu")."""
    try:
        return int(text)
    except ValueError:
        raise CommandError("nombre entier attendu")


def check_positive(value, label):
    """Vérifie que value est strictement supérieure à 0.
    Sinon : CommandError("<label> doit être strictement positif")."""
    if value <= 0:
        raise CommandError(f"{label} doit être strictement positif")


def check_name(offre, name):
    """Vérifie qu'un nom est utilisable pour un nouveau diplôme (RG-05, RG-06, RG-25)."""
    if not isinstance(name, str):
        raise CommandError("le nom doit être une chaîne de caractères")

    if not name:
        raise CommandError("le nom ne peut pas être vide")

    if any(c.isspace() for c in name):
        raise CommandError("le nom doit être un seul mot")

    if name.upper() in RESERVED_WORDS:
        raise CommandError("le nom est réservé")

    if offre.trouverDiplome(name) is not None:
        raise CommandError(f"le diplôme '{name}' existe déjà")
