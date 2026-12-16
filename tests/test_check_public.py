"""Tests de scripts/check_public.py, lancé comme en CI sur des arbres de fixtures.

Chaque test correspond à une ligne de « Testing Decisions » de la spec (issue #1).
La liste privée est factice et créée dans un dossier temporaire : jamais commitée.
"""
import os
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "check_public.py"
FIXTURES = REPO / "tests" / "fixtures"

# Termes factices : un nom à deux mots avec accents, un mot court.
DENYLIST = "Liste privée factice\n- Zéphyrine Ötterblom\n- `Quirlo`\n"
BLOCKED_WORDS = ("zephyrine", "otterblom", "quirlo")


def plain(text):
    text = unicodedata.normalize("NFKD", text.casefold())
    return "".join(c for c in text if not unicodedata.combining(c))


class CheckPublicTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.denylist = Path(cls._tmp.name) / "liste-privee.md"
        cls.denylist.write_text(DENYLIST, encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()

    def run_check(self, fixture, denylist=None):
        env = {k: v for k, v in os.environ.items() if k != "INFOS_MOBILITE_DENYLIST"}
        if denylist is not None:
            env["INFOS_MOBILITE_DENYLIST"] = str(denylist)
        result = subprocess.run(
            [sys.executable, str(SCRIPT), str(FIXTURES / fixture)],
            capture_output=True, text=True, encoding="utf-8", env=env,
        )
        return result.returncode, result.stdout + result.stderr

    def assert_finding(self, fixture, expected, denylist=None):
        code, out = self.run_check(fixture, denylist)
        self.assertEqual(code, 1, out)
        for line in expected:
            self.assertIn(line, out)

    def test_fichier_propre_passe(self):
        code, out = self.run_check("propre")
        self.assertEqual(code, 0, out)
        code, out = self.run_check("propre", self.denylist)
        self.assertEqual(code, 0, out)

    def test_adresse_mail_echoue(self):
        self.assert_finding("mail", ["notes.md:1: adresse mail"])

    def test_telephone_echoue(self):
        self.assert_finding("telephone", ["notes.md:1: téléphone", "notes.md:2: téléphone"])

    def test_iban_echoue(self):
        self.assert_finding("iban", ["notes.md:1: IBAN"])

    def test_personnummer_echoue(self):
        self.assert_finding("personnummer", ["notes.md:1: personnummer"])

    def test_fait_sans_provenance_echoue(self):
        code, out = self.run_check("sans_provenance")
        self.assertEqual(code, 1, out)
        self.assertIn("socle/cadre.md:3: fait sans source datée", out)
        self.assertIn("socle/cadre.md:5: fait sans source datée", out)
        self.assertNotIn("socle/cadre.md:4:", out)
        self.assert_finding("date_invalide", [
            "pays/suede.md:1: date de vérification invalide",
            "pays/suede.md:2: date de vérification dans le futur",
        ])

    def test_nom_de_la_liste_privee_echoue(self):
        for fixture in ("nom_accents", "nom_sans_accents", "nom_majuscules", "nom_coupe"):
            with self.subTest(fixture=fixture):
                self.assert_finding(fixture, ["notes.md:1: nom bloqué"], self.denylist)
                code, out = self.run_check(fixture)
                self.assertEqual(code, 0, "sans liste privée, rien à signaler\n" + out)
        self.assert_finding("nom_chemin", ["nom bloqué dans un nom de fichier"], self.denylist)

    def test_nom_inclus_dans_un_mot_plus_long_ne_declenche_pas(self):
        code, out = self.run_check("nom_inclus", self.denylist)
        self.assertEqual(code, 0, out)

    def test_modele_de_page_pays_exempte_de_provenance(self):
        code, out = self.run_check("modele")
        self.assertEqual(code, 0, out)

    def test_sortie_ne_contient_jamais_le_terme_bloque(self):
        for fixture in ("nom_accents", "nom_sans_accents", "nom_majuscules", "nom_coupe", "nom_chemin"):
            with self.subTest(fixture=fixture):
                code, out = self.run_check(fixture, self.denylist)
                self.assertEqual(code, 1, out)
                for word in BLOCKED_WORDS:
                    self.assertNotIn(word, plain(out))

    def test_chemins_exclus(self):
        code, out = self.run_check("exclusions")
        self.assertEqual(code, 0, out)

    def test_liste_privee_illisible_est_une_erreur(self):
        code, out = self.run_check("propre", Path(self._tmp.name) / "absente.md")
        self.assertEqual(code, 2, out)

    def test_aide(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--help"],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0)
        self.assertIn("INFOS_MOBILITE_DENYLIST", result.stdout)


if __name__ == "__main__":
    unittest.main()
