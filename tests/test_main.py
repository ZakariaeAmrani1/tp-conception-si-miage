"""Tests unitaires pour src/main.py (US-01, NF-03, NF-09)."""

import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from src.main import _is_exit, main, run_file, run_repl
from src.modele import Offre


class TestMain(unittest.TestCase):
    def test_is_exit(self):
        self.assertTrue(_is_exit(["EXIT"]))
        self.assertTrue(_is_exit(["exit"]))
        self.assertFalse(_is_exit(["EXIT", "1"]))
        self.assertFalse(_is_exit(["HELP"]))

    def test_run_file_introuvable(self):
        offre = Offre()
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = run_file(offre, "fichier_inexistant_xyz.txt")
        self.assertEqual(code, 1)
        self.assertEqual(buf.getvalue().strip(), "ERREUR : fichier introuvable")

    def test_run_file_execute_et_numero_ligne_et_exit(self):
        contenu = (
            "-- commentaire\n"
            "\n"
            "SELECT YEAR 1\n"
            "CREATE DEGREE LicInfo Licence 120\n"
            "SELECT YEAR 2\n"
            "EXIT\n"
            "CREATE DEGREE Ignore Master 50\n"
        )
        fd, path = tempfile.mkstemp(suffix=".txt", text=True)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(contenu)

            offre = Offre()
            buf = io.StringIO()
            with redirect_stdout(buf):
                code = run_file(offre, path)
        finally:
            os.remove(path)

        self.assertEqual(code, 0)
        lines = buf.getvalue().strip().splitlines()
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], "ERREUR : ligne 3 : aucun diplôme sélectionné")
        self.assertTrue(lines[1].startswith("OK :"))
        self.assertEqual(lines[2], "OK : année 2 sélectionnée")
        self.assertIsNone(offre.trouverDiplome("Ignore"))

    def test_run_repl_commandes_et_eof(self):
        offre = Offre()
        buf = io.StringIO()
        inputs = ["help", "CREATE DEGREE MasterIA Master 40", EOFError()]
        with patch("builtins.input", side_effect=inputs), redirect_stdout(buf):
            run_repl(offre)
        output = buf.getvalue()
        self.assertIn("Commandes disponibles :", output)
        self.assertIn("OK : diplôme 'MasterIA' créé", output)

    def test_main_dispatch_repl_et_fichier(self):
        with patch("src.main.run_repl") as mock_repl:
            self.assertEqual(main([]), 0)
            mock_repl.assert_called_once()

        with patch("src.main.run_file", return_value=0) as mock_file:
            self.assertEqual(main(["commands.txt"]), 0)
            mock_file.assert_called_once()


if __name__ == "__main__":
    unittest.main()
