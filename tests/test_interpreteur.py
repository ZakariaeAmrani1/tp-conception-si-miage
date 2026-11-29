"""Tests unitaires pour src/interpreteur.py (US-01, US-02)."""

import unittest

from src.interpreteur import HELP_TEXT, execute, split_line
from src.modele import Offre


class TestInterpreteur(unittest.TestCase):
    def setUp(self):
        self.offre = Offre()

    def test_split_line(self):
        self.assertEqual(split_line("  CREATE   DEGREE  Lic  Licence  100 "), [
            "CREATE", "DEGREE", "Lic", "Licence", "100"
        ])
        self.assertEqual(split_line(""), [])
        self.assertEqual(split_line("   -- commentaire"), [])
        self.assertEqual(
            split_line("SELECT YEAR 2 -- fin"),
            ["SELECT", "YEAR", "2"],
        )

    def test_execute_vide_et_help(self):
        self.assertIsNone(execute(self.offre, []))
        self.assertEqual(execute(self.offre, ["help"]), HELP_TEXT)
        self.assertEqual(execute(self.offre, ["HELP"]), HELP_TEXT)

    def test_execute_commandes_it1(self):
        res = execute(self.offre, ["create", "degree", "LicInfo", "Licence", "120"])
        self.assertTrue(res.startswith("OK :"))

        res = execute(self.offre, ["select", "year", "2"])
        self.assertTrue(res.startswith("OK :"))

        res = execute(self.offre, ["select", "degree", "LicInfo"])
        self.assertTrue(res.startswith("OK :"))
        self.assertEqual(self.offre.get_selected_year(), 1)

        res = execute(self.offre, ["display", "types"])
        self.assertIn("LICENCEPRO", res)
        self.assertIn("DISPLAY TYPES", HELP_TEXT)

    def test_execute_erreurs_sans_exception(self):
        res = execute(self.offre, ["SELECT", "YEAR", "abc"])
        self.assertEqual(res, "ERREUR : nombre entier attendu")

        res = execute(self.offre, ["CREATE", "DEGREE", "delete", "Licence", "50"])
        self.assertEqual(res, "ERREUR : le nom est réservé")

    def test_execute_commandes_futures_et_inconnues(self):
        for mots in (["CREATE", "UE", "Python"], ["ASSIGN", "X"], ["GET", "HOURS", "ALL"]):
            self.assertEqual(
                execute(self.offre, mots),
                "ERREUR : commande pas encore disponible",
            )
        self.assertEqual(execute(self.offre, ["FOOBAR"]), "ERREUR : commande inconnue")


if __name__ == "__main__":
    unittest.main()
