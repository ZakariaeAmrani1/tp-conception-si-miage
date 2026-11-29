"""Modèle du domaine pour l'itération 1 : Offre, Diplome, TypeDiplome."""

DEFAULT_TYPES = (
    ("LICENCEPRO", 1),
    ("LICENCE", 3),
    ("BUT", 3),
    ("MASTER", 2),
)


class Offre:
    """Représente l'offre de formation universitaire."""

    def __init__(self):
        self.anneeSelectionnee = None
        self.diplomeSelectionne = None
        self.diplomes = []
        self.typesDiplome = [
            TypeDiplome(nom, nb_annees) for nom, nb_annees in DEFAULT_TYPES
        ]

    def creerDiplome(self, nom, type_nom, nbEtudiantsMax):
        """Crée un diplôme, l'ajoute à l'offre et le sélectionne à l'année 1."""
        type_diplome = self.trouverTypeDiplome(type_nom)
        if type_diplome is None:
            raise ValueError(f"le type de diplôme '{type_nom}' n'existe pas")
        diplome = Diplome(nom, type_diplome, nbEtudiantsMax)
        self.diplomes.append(diplome)
        self.diplomeSelectionne = diplome
        self.anneeSelectionnee = 1
        return diplome

    def selectionnerDiplome(self, nom):
        """Sélectionne un diplôme par son nom et remet l'année à 1."""
        diplome = self.trouverDiplome(nom)
        if diplome is None:
            return None
        self.diplomeSelectionne = diplome
        self.anneeSelectionnee = 1
        return diplome

    def selectionnerAnnee(self, annee):
        """Sélectionne une année pour le diplôme actuellement sélectionné."""
        if self.diplomeSelectionne is None:
            raise ValueError("aucun diplôme sélectionné")
        if not (1 <= annee <= self.diplomeSelectionne.nbAnnees):
            raise ValueError(
                f"l'année doit être comprise entre 1 et {self.diplomeSelectionne.nbAnnees}"
            )
        self.anneeSelectionnee = annee

    def trouverDiplome(self, nom):
        """Retourne le diplôme portant ce nom, ou None s'il est introuvable."""
        for diplome in self.diplomes:
            if diplome.nom == nom:
                return diplome
        return None

    def ajouterTypeDiplome(self, nom, nbAnnees):
        """Ajoute un type de diplôme à l'offre."""
        type_diplome = TypeDiplome(nom, nbAnnees)
        self.typesDiplome.append(type_diplome)
        return type_diplome

    def trouverTypeDiplome(self, nom):
        """Retourne le TypeDiplome portant ce nom (insensible à la casse), ou None."""
        cible = nom.upper()
        for type_diplome in self.typesDiplome:
            if type_diplome.nom == cible:
                return type_diplome
        return None

    def get_selected_diplome(self):
        return self.diplomeSelectionne

    def get_selected_year(self):
        return self.anneeSelectionnee

    def get_diplomes(self):
        return self.diplomes

    def __str__(self):
        diplome_strs = [str(diplome) for diplome in self.diplomes]
        return (
            f"Offre(anneeSelectionnee={self.anneeSelectionnee}, "
            f"diplomeSelectionne={self.diplomeSelectionne}, "
            f"diplomes=[{', '.join(diplome_strs)}])"
        )


class Diplome:
    """Représente un diplôme universitaire."""

    def __init__(self, nom, type_diplome, nbEtudiantsMax):
        self.nom = nom
        self.type = type_diplome
        self.nbEtudiantsMax = nbEtudiantsMax
        self.nbAnnees = type_diplome.nbAnnees
        self.nbEcts = self.nbAnnees * 60

    def __str__(self):
        return (
            f"Diplome(nom={self.nom}, type={self.type.nom}, "
            f"nbEtudiantsMax={self.nbEtudiantsMax}, "
            f"nbAnnees={self.nbAnnees}, nbEcts={self.nbEcts})"
        )


class TypeDiplome:
    """Représente un type de diplôme (LICENCEPRO, LICENCE, BUT, MASTER)."""

    def __init__(self, nom, nbAnnees):
        self.nom = nom.upper()
        self.nbAnnees = nbAnnees

    def __str__(self):
        return f"TypeDiplome(nom={self.nom}, nbAnnees={self.nbAnnees})"
