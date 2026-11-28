"""Tests de l'interpréteur (US-01, US-02) : découpage d'une ligne, choix de la commande
et transformation des erreurs en messages."""
import unittest
from unittest.mock import patch

from src import interpreteur
from src.validation import CommandError


class SplitLineTest(unittest.TestCase):
    """split_line découpe une ligne en mots.
    Une ligne vide ou un commentaire donne une liste vide."""

    def test_splits_on_spaces(self):
        result = interpreteur.split_line("CREATE DEGREE LicenceInfo Licence 120")
        self.assertEqual(result, ["CREATE", "DEGREE", "LicenceInfo", "Licence", "120"])

    def test_ignores_extra_spaces_and_tabs(self):
        result = interpreteur.split_line("  SELECT   YEAR \t 2  ")
        self.assertEqual(result, ["SELECT", "YEAR", "2"])

    def test_removes_trailing_newline(self):
        # une ligne lue dans un fichier se termine par un retour à la ligne
        self.assertEqual(interpreteur.split_line("EXIT\n"), ["EXIT"])

    def test_removes_windows_line_ending(self):
        self.assertEqual(interpreteur.split_line("EXIT\r\n"), ["EXIT"])

    def test_keeps_case_of_words(self):
        result = interpreteur.split_line("create degree MaLicence")
        self.assertEqual(result, ["create", "degree", "MaLicence"])

    def test_single_word(self):
        self.assertEqual(interpreteur.split_line("EXIT"), ["EXIT"])

    def test_empty_line_gives_empty_list(self):
        self.assertEqual(interpreteur.split_line(""), [])

    def test_newline_only_gives_empty_list(self):
        self.assertEqual(interpreteur.split_line("\n"), [])

    def test_spaces_only_gives_empty_list(self):
        self.assertEqual(interpreteur.split_line("   \t  "), [])

    def test_comment_gives_empty_list(self):
        self.assertEqual(interpreteur.split_line("-- cette ligne ne sera pas interprétée"), [])

    def test_indented_comment_gives_empty_list(self):
        self.assertEqual(interpreteur.split_line("    -- commentaire"), [])

    def test_comment_without_space_gives_empty_list(self):
        self.assertEqual(interpreteur.split_line("--commentaire"), [])


class ExecuteTest(unittest.TestCase):
    """execute choisit la fonction de commandes.py qui correspond aux mots reçus
    et renvoie le message à afficher."""

    def setUp(self):
        # setUp est lancée avant chaque test.
        # L'interpréteur ne lit pas l'offre : il la transmet. Un objet quelconque suffit.
        self.offre = object()

    # --- commandes inconnues ---------------------------------------------------

    def test_unknown_command(self):
        result = interpreteur.execute(self.offre, ["BLABLA"])
        self.assertEqual(result, "ERREUR : commande inconnue")

    def test_keyword_alone_is_unknown(self):
        result = interpreteur.execute(self.offre, ["CREATE"])
        self.assertEqual(result, "ERREUR : commande inconnue")

    def test_unknown_second_word_is_unknown(self):
        result = interpreteur.execute(self.offre, ["CREATE", "BLABLA", "x"])
        self.assertEqual(result, "ERREUR : commande inconnue")

    def test_empty_tokens_is_unknown(self):
        # normalement la boucle principale n'appelle pas execute avec une ligne vide
        result = interpreteur.execute(self.offre, [])
        self.assertEqual(result, "ERREUR : commande inconnue")

    # --- commandes du sujet pas encore disponibles ----------------------------------

    def test_future_commands_are_not_available_yet(self):
        future_commands = [
            ["CREATE", "UE", "Python", "15", "10", "10", "10"],
            ["CREATE", "TEACHER", "Dupont", "Marie"],
            ["ASSIGN", "Python", "Dupont", "10"],
            ["ASSIGN", "UE", "Python", "MasterBio", "2"],
            ["EDIT", "DEGREE", "LicInfo", "LicenceInfo", "60"],
            ["EDIT", "UE", "Python", "ProgPython", "15", "10", "10", "10"],
            ["DELETE", "UE", "Python"],
            ["GET", "HOURS", "ALL"],
            ["GET", "COST", "ALL"],
            ["GET", "COVER", "ALL"],
            ["DISPLAY", "GRAPH", "LicenceInfo"],
            ["TRACE", "GRAPH", "LicenceInfo", "sortie.png"],
        ]
        for tokens in future_commands:
            # subTest : chaque commande est testée et signalée séparément
            with self.subTest(tokens=tokens):
                result = interpreteur.execute(self.offre, tokens)
                self.assertEqual(result, "ERREUR : commande pas encore disponible")

    def test_future_commands_are_case_insensitive(self):
        result = interpreteur.execute(self.offre, ["get", "hours", "all"])
        self.assertEqual(result, "ERREUR : commande pas encore disponible")

    # --- commandes disponibles -----------------------------------------------------------

    def test_create_degree_is_dispatched(self):
        # patch remplace temporairement create_degree par un faux, qui note comment il est appelé
        with patch("src.commandes.create_degree", return_value="OK test") as fake:
            result = interpreteur.execute(
                self.offre, ["CREATE", "DEGREE", "LicenceInfo", "Licence", "120"])
        self.assertEqual(result, "OK test")
        fake.assert_called_once_with(self.offre, ["LicenceInfo", "Licence", "120"])

    def test_select_degree_is_dispatched(self):
        with patch("src.commandes.select_degree", return_value="OK test") as fake:
            result = interpreteur.execute(self.offre, ["SELECT", "DEGREE", "LicenceInfo"])
        self.assertEqual(result, "OK test")
        fake.assert_called_once_with(self.offre, ["LicenceInfo"])

    def test_select_year_is_dispatched(self):
        with patch("src.commandes.select_year", return_value="OK test") as fake:
            result = interpreteur.execute(self.offre, ["SELECT", "YEAR", "2"])
        self.assertEqual(result, "OK test")
        fake.assert_called_once_with(self.offre, ["2"])

    def test_only_the_right_command_is_called(self):
        with patch("src.commandes.create_degree") as create_fake, \
                patch("src.commandes.select_degree", return_value="OK test") as select_fake:
            interpreteur.execute(self.offre, ["SELECT", "DEGREE", "LicenceInfo"])
        create_fake.assert_not_called()
        select_fake.assert_called_once()

    def test_keywords_are_case_insensitive(self):
        with patch("src.commandes.create_degree", return_value="OK test") as fake:
            interpreteur.execute(self.offre, ["create", "degree", "MaLicence", "Licence", "10"])
        # les mots-clés passent en majuscules, mais les arguments gardent leur casse
        fake.assert_called_once_with(self.offre, ["MaLicence", "Licence", "10"])

    def test_mixed_case_keywords(self):
        with patch("src.commandes.select_year", return_value="OK test") as fake:
            interpreteur.execute(self.offre, ["Select", "yEaR", "3"])
        fake.assert_called_once_with(self.offre, ["3"])

    def test_missing_arguments_are_left_to_the_command(self):
        # compter les arguments est le travail de la commande (US-02), pas de l'interpréteur
        with patch("src.commandes.create_degree", return_value="OK test") as fake:
            interpreteur.execute(self.offre, ["CREATE", "DEGREE"])
        fake.assert_called_once_with(self.offre, [])

    def test_extra_arguments_are_left_to_the_command(self):
        with patch("src.commandes.select_year", return_value="OK test") as fake:
            interpreteur.execute(self.offre, ["SELECT", "YEAR", "2", "3"])
        fake.assert_called_once_with(self.offre, ["2", "3"])

    # --- erreurs levées par les commandes ------------------------------------------------------

    def test_command_error_becomes_error_message(self):
        with patch("src.commandes.create_degree", side_effect=CommandError("nom déjà utilisé")):
            result = interpreteur.execute(
                self.offre, ["CREATE", "DEGREE", "LicenceInfo", "Licence", "120"])
        self.assertEqual(result, "ERREUR : nom déjà utilisé")

    def test_command_error_from_each_available_command(self):
        cases = [
            ("src.commandes.create_degree", ["CREATE", "DEGREE", "X", "Licence", "10"]),
            ("src.commandes.select_degree", ["SELECT", "DEGREE", "X"]),
            ("src.commandes.select_year", ["SELECT", "YEAR", "2"]),
        ]
        for target, tokens in cases:
            with self.subTest(command=tokens[:2]):
                with patch(target, side_effect=CommandError("message de test")):
                    result = interpreteur.execute(self.offre, tokens)
                self.assertEqual(result, "ERREUR : message de test")

    def test_unexpected_exception_does_not_crash(self):
        # NF-03 : jamais de trace d'exception pour l'utilisateur
        with patch("src.commandes.select_year", side_effect=RuntimeError("boom")):
            result = interpreteur.execute(self.offre, ["SELECT", "YEAR", "2"])
        self.assertEqual(result, "ERREUR : erreur interne")


if __name__ == "__main__":
    unittest.main()