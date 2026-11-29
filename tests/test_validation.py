"""Tests unitaires pour src/validation.py (US-02)."""

import unittest

from src.modele import Offre
from src.validation import (
    CommandError,
    check_arg_count,
    check_name,
    check_positive,
    parse_int,
)


class TestValidation(unittest.TestCase):
    def setUp(self):
        self.offre = Offre()

    def test_check_arg_count(self):
        check_arg_count(["a", "b"], 2, "CMD <a> <b>")
        for args in (["a"], ["a", "b", "c"]):
            with self.assertRaises(CommandError) as ctx:
                check_arg_count(args, 2, "CMD <a> <b>")
            self.assertIn("CMD <a> <b>", str(ctx.exception))

    def test_parse_int(self):
        self.assertEqual(parse_int("42"), 42)
        self.assertEqual(parse_int("0"), 0)
        self.assertEqual(parse_int("-5"), -5)
        for bad in ("abc", "12.5", ""):
            with self.assertRaises(CommandError):
                parse_int(bad)

    def test_check_positive(self):
        check_positive(1, "effectif")
        for val in (0, -3):
            with self.assertRaises(CommandError) as ctx:
                check_positive(val, "effectif")
            self.assertIn("effectif", str(ctx.exception))

    def test_check_name_valide_et_casse(self):
        check_name(self.offre, "LicenceInfo")
        self.offre.creerDiplome("LicenceInfo", "Licence", 100)
        check_name(self.offre, "licenceinfo")

    def test_check_name_invalide(self):
        self.offre.creerDiplome("LicenceInfo", "Licence", 100)
        invalid_names = [
            123,
            "",
            "Licence Info",
            "ALL",
            "delete",
            "Create",
            "LicenceInfo",
        ]
        for bad in invalid_names:
            with self.assertRaises(CommandError):
                check_name(self.offre, bad)


if __name__ == "__main__":
    unittest.main()
