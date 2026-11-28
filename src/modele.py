class offre:
    def __init__(self):
        self.anneeSelectionnee = None
        self.diplomeSelectionne = None
        self.diplomes = []
        self.typesDiplome = []

    def creerDiplome(self, nom, type, nbEtudiantsMax, nbAnnees):
        diplome = Diplome(nom, type, nbEtudiantsMax, nbAnnees)
        self.diplomes.append(diplome)
        return diplome

    def selectionnerDiplome(self, nom):
        for diplome in self.diplomes:
            if diplome.nom == nom:
                self.diplomeSelectionne = diplome
                self.anneeSelectionnee = 1
                return diplome
        return None

    def selectionnerAnnee(self, annee):
        if self.diplomeSelectionne is not None and 1 <= annee <= self.diplomeSelectionne.nbAnnees:
            self.anneeSelectionnee = annee
        else:
            raise ValueError("Année invalide ou aucun diplôme sélectionné.")

    def trouverDiplome(self, nom):
        for diplome in self.diplomes:
            if diplome.nom == nom:
                return diplome
        return None

    def ajouterTypeDiplome(self, nom, nbAnnees):
        type_diplome = TypeDiplome(nom, nbAnnees)
        self.typesDiplome.append(type_diplome)
        return type_diplome

    def trouverTypeDiplome(self, nom):
        for type_diplome in self.typesDiplome:
            if type_diplome.nom == nom:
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
        return f"Offre(anneeSelectionnee={self.anneeSelectionnee}, diplomeSelectionne={self.diplomeSelectionne}, diplomes=[{', '.join(diplome_strs)}])"



class Diplome:
    def __init__(self, nom, type, nbEtudiantsMax, nbAnnees):
        self.nom = nom
        self.type = type
        self.nbEtudiantsMax = nbEtudiantsMax
        self.nbAnnees = nbAnnees
        self.nbEcts = self.nbAnnees * 60

    def __str__(self):
        return f"Diplome(nom={self.nom}, type={self.type}, nbEtudiantsMax={self.nbEtudiantsMax}, nbAnnees={self.nbAnnees}, nbEcts={self.nbEcts})"

class TypeDiplome:
    def __init__(self, nom, nbAnnees):
        self.nom = nom
        self.nbAnnees = nbAnnees

    def __str__(self):
        return f"TypeDiplome(nom={self.nom}, nbAnnees={self.nbAnnees})"