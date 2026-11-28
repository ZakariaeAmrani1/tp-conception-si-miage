from validation import CommandError, check_arg_count, parse_int, check_positive, check_name

def create_degree(offre, args):
    try:
        check_arg_count(args, 3, "CREATE DEGREE")
    except CommandError as e:
        return f"ERREUR : {str(e)}"
    
    nom, typeNom, nbEtudiantsMax_str = args
    try:
        nbEtudiantsMax = parse_int(nbEtudiantsMax_str)
    except CommandError as e:
        return f"ERREUR : {str(e)}"

    try:
        check_positive(nbEtudiantsMax, "Nombre d'étudiants maximum")
    except CommandError as e:
        return f"ERREUR : {str(e)}"

    try:
        check_name(offre, nom)
    except CommandError as e:
        return f"ERREUR : {str(e)}"

    type_diplome = offre.trouverTypeDiplome(typeNom)
    if type_diplome is None:
        return f"ERREUR : le type de diplôme '{typeNom}' n'existe pas"
    
    offre.creerDiplome(nom, typeNom, nbEtudiantsMax, type_diplome.nbAnnees) 
    return f"Diplôme '{nom}' créé avec succès"


def select_degree(offre, args):
    try:
        check_arg_count(args, 1, "SELECT DEGREE")
    except CommandError as e:
        return f"ERREUR : {str(e)}"
    
    nom = args[0]
    diplome = offre.selectionnerDiplome(nom)
    if diplome is None:
        return f"ERREUR : le diplôme '{nom}' n'existe pas"
    return f"Diplôme '{nom}' sélectionné"


def select_year(offre, args):
    try:
        check_arg_count(args, 1, "SELECT YEAR")
    except CommandError as e:
        return f"ERREUR : {str(e)}"

    try:
        annee = parse_int(args[0])
    except ValueError:
        return "ERREUR : l'année doit être un entier"

    try:
        offre.selectionnerAnnee(annee)
    except ValueError as e:
        return f"ERREUR : {str(e)}"
    
    return f"Année '{annee}' sélectionnée"