"""Tests unitaires pour src/commandes.py (US-03, US-04)."""

import unittest

from src.commandes import create_degree, display_types, select_degree, select_year
from src.modele import Offre
from src.validation import CommandError


class TestCommandes(unittest.TestCase):
    def setUp(self):
        self.offre = Offre()

    def test_create_degree_valide_et_types(self):
        cases = [
            ("LicPro", "licencepro", "30", 1, 60),
            ("LicInfo", "Licence", "120", 3, 180),
            ("BUTInfo", "but", "90", 3, 180),
            ("MasterIA", "MASTER", "45", 2, 120),
        ]
        for nom, type_nom, effectif, nb_ans, ects in cases:
            res = create_degree(self.offre, [nom, type_nom, effectif])
            self.assertTrue(res.startswith("OK :"))
            self.assertEqual(self.offre.get_selected_diplome().nom, nom)
            self.assertEqual(self.offre.get_selected_year(), 1)
            self.assertEqual(self.offre.get_selected_diplome().nbAnnees, nb_ans)
            self.assertEqual(self.offre.get_selected_diplome().nbEcts, ects)

    def test_create_degree_erreurs(self):
        create_degree(self.offre, ["LicInfo", "Licence", "120"])
        bad_calls = [
            ["LicInfo", "Licence"],
            ["Lic2", "Licence", "abc"],
            ["Lic2", "Licence", "0"],
            ["Lic2", "Licence", "-10"],
            ["ALL", "Licence", "50"],
            ["delete", "Licence", "50"],
            ["LicInfo", "Licence", "50"],
            ["Lic2", "Inconnu", "50"],
        ]
        for args in bad_calls:
            with self.assertRaises(CommandError):
                create_degree(self.offre, args)

    def test_select_degree_valide_et_erreurs(self):
        create_degree(self.offre, ["LicInfo", "Licence", "120"])
        select_year(self.offre, ["3"])
        create_degree(self.offre, ["MasterIA", "Master", "40"])

        res = select_degree(self.offre, ["LicInfo"])
        self.assertTrue(res.startswith("OK :"))
        self.assertEqual(self.offre.get_selected_diplome().nom, "LicInfo")
        self.assertEqual(self.offre.get_selected_year(), 1)

        for args in ([], ["LicInfo", "extra"], ["Inexistant"]):
            with self.assertRaises(CommandError):
                select_degree(self.offre, args)

    def test_select_year_valide_et_erreurs(self):
        with self.assertRaises(CommandError) as ctx:
            select_year(self.offre, ["1"])
        self.assertIn("aucun diplôme sélectionné", str(ctx.exception))

        create_degree(self.offre, ["MasterIA", "Master", "40"])
        res = select_year(self.offre, ["2"])
        self.assertTrue(res.startswith("OK :"))
        self.assertEqual(self.offre.get_selected_year(), 2)

        for args in ([], ["1", "2"], ["abc"], ["0"], ["3"]):
            with self.assertRaises(CommandError):
                select_year(self.offre, args)

    def test_display_types_valide_et_erreurs(self):
        res = display_types(self.offre, [])
        for nom in ("LICENCEPRO", "LICENCE", "BUT", "MASTER"):
            self.assertIn(nom, res)
        with self.assertRaises(CommandError):
            display_types(self.offre, ["extra"])


if __name__ == "__main__":
    unittest.main()
