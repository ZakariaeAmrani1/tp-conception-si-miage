from commandes import create_degree
from commandes import select_degree
from commandes import select_year

def split_line(line):
    line = line.strip()
    if "--" in line:
        line = line.split("--", 1)[0].strip()
    if line == "":
        return []
    else:
        return line.split()

def execute(offre, mots):
    if len(mots) == 0:
        return "ERREUR : commande inconnue"
    elif mots[0].upper() == "CREATE" and len(mots) > 1 and mots[1].upper() == "DEGREE":
        return create_degree(offre, mots[2:])
    elif mots[0].upper() == "SELECT" and len(mots) > 1 and mots[1].upper() == "DEGREE":
        return select_degree(offre, mots[2:])
    elif mots[0].upper() == "SELECT" and len(mots) > 1 and mots[1].upper() == "YEAR":
        return select_year(offre, mots[2:])
    else:
        return "ERREUR : commande pas encore disponible"