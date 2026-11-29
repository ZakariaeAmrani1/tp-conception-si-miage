"""Implémentation des commandes de l'itération 1.

Chaque fonction lève CommandError en cas d'erreur et retourne une chaîne
commençant par 'OK' en cas de succès (NF-09).
"""

from src.validation import (
    CommandError,
    check_arg_count,
    check_name,
    check_positive,
    parse_int,
)


def create_degree(offre, args):
    """CREATE DEGREE <nom> <type> <max>"""
    check_arg_count(args, 3, "CREATE DEGREE <nom> <type> <max>")
    nom, type_nom, nb_etudiants_max_str = args

    nb_etudiants_max = parse_int(nb_etudiants_max_str)
    check_positive(nb_etudiants_max, "le nombre d'étudiants maximum")
    check_name(offre, nom)

    type_diplome = offre.trouverTypeDiplome(type_nom)
    if type_diplome is None:
        raise CommandError(f"le type de diplôme '{type_nom}' n'existe pas")

    offre.creerDiplome(nom, type_nom, nb_etudiants_max)
    ects = type_diplome.nbAnnees * 60
    return f"OK : diplôme '{nom}' créé ({type_diplome.nbAnnees} an(s), {ects} ECTS)"


def select_degree(offre, args):
    """SELECT DEGREE <nom>"""
    check_arg_count(args, 1, "SELECT DEGREE <nom>")
    nom = args[0]

    diplome = offre.selectionnerDiplome(nom)
    if diplome is None:
        raise CommandError(f"le diplôme '{nom}' n'existe pas")
    return f"OK : diplôme '{nom}' sélectionné"


def select_year(offre, args):
    """SELECT YEAR <année>"""
    check_arg_count(args, 1, "SELECT YEAR <année>")
    annee = parse_int(args[0])

    try:
        offre.selectionnerAnnee(annee)
    except ValueError as err:
        raise CommandError(str(err)) from err

    return f"OK : année {annee} sélectionnée"


def display_types(offre, args):
    """DISPLAY TYPES"""
    check_arg_count(args, 0, "DISPLAY TYPES")
    lignes = ["Types de diplôme disponibles :"]
    for t in offre.typesDiplome:
        lignes.append(f"- {t.nom} : {t.nbAnnees} an(s), {t.nbAnnees * 60} ECTS")
    return "\n".join(lignes)
