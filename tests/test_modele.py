"""Tests unitaires pour src/modele.py (TI-01, US-03, US-04)."""

import unittest

from src.modele import Diplome, Offre, TypeDiplome


class TestModele(unittest.TestCase):
    def setUp(self):
        self.offre = Offre()

    def test_init_defaults(self):
        self.assertIsNone(self.offre.get_selected_diplome())
        self.assertIsNone(self.offre.get_selected_year())
        self.assertEqual(self.offre.get_diplomes(), [])
        expected_types = {"LICENCEPRO": 1, "LICENCE": 3, "BUT": 3, "MASTER": 2}
        actual_types = {t.nom: t.nbAnnees for t in self.offre.typesDiplome}
        self.assertEqual(actual_types, expected_types)

    def test_trouver_et_ajouter_type_diplome(self):
        self.assertEqual(self.offre.trouverTypeDiplome("Licence").nbAnnees, 3)
        self.assertEqual(self.offre.trouverTypeDiplome("licence").nom, "LICENCE")
        self.assertIsNone(self.offre.trouverTypeDiplome("Doctorat"))
        ajoute = self.offre.ajouterTypeDiplome("Doctorat", 3)
        self.assertIsInstance(ajoute, TypeDiplome)
        self.assertEqual(ajoute.nom, "DOCTORAT")
        self.assertIs(self.offre.trouverTypeDiplome("doctorat"), ajoute)

    def test_creer_diplome_selectionne_et_deduit_ects(self):
        diplome = self.offre.creerDiplome("LicenceInfo", "Licence", 120)
        self.assertIsInstance(diplome, Diplome)
        self.assertEqual(diplome.nom, "LicenceInfo")
        self.assertEqual(diplome.type.nom, "LICENCE")
        self.assertEqual(diplome.nbEtudiantsMax, 120)
        self.assertEqual(diplome.nbAnnees, 3)
        self.assertEqual(diplome.nbEcts, 180)
        self.assertIs(self.offre.get_selected_diplome(), diplome)
        self.assertEqual(self.offre.get_selected_year(), 1)
        self.assertEqual(self.offre.get_diplomes(), [diplome])

    def test_creer_diplome_type_inconnu(self):
        with self.assertRaises(ValueError):
            self.offre.creerDiplome("Test", "Inconnu", 50)

    def test_trouver_diplome_respecte_casse(self):
        d = self.offre.creerDiplome("LicenceInfo", "Licence", 100)
        self.assertIs(self.offre.trouverDiplome("LicenceInfo"), d)
        self.assertIsNone(self.offre.trouverDiplome("licenceinfo"))

    def test_selectionner_diplome(self):
        d1 = self.offre.creerDiplome("LicenceInfo", "Licence", 100)
        self.offre.selectionnerAnnee(3)
        self.offre.creerDiplome("MasterIA", "Master", 40)

        res = self.offre.selectionnerDiplome("LicenceInfo")
        self.assertIs(res, d1)
        self.assertIs(self.offre.get_selected_diplome(), d1)
        self.assertEqual(self.offre.get_selected_year(), 1)
        self.assertIsNone(self.offre.selectionnerDiplome("Inexistant"))

    def test_selectionner_annee_valide_et_erreurs(self):
        with self.assertRaises(ValueError) as ctx:
            self.offre.selectionnerAnnee(1)
        self.assertIn("aucun diplôme sélectionné", str(ctx.exception))

        self.offre.creerDiplome("MasterIA", "Master", 40)
        self.offre.selectionnerAnnee(2)
        self.assertEqual(self.offre.get_selected_year(), 2)

        for invalide in (0, 3, -1):
            with self.assertRaises(ValueError):
                self.offre.selectionnerAnnee(invalide)

    def test_str_representations(self):
        d = self.offre.creerDiplome("BUTInfo", "BUT", 80)
        self.assertIn("BUTInfo", str(d))
        self.assertIn("BUT", str(d.type))
        self.assertIn("BUTInfo", str(self.offre))


if __name__ == "__main__":
    unittest.main()
