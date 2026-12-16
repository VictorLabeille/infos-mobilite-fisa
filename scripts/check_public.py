#!/usr/bin/env python3
"""Contrôle avant publication : données personnelles et provenance des faits.

Parcourt l'arbre d'un dépôt et signale :
- les motifs génériques (adresse mail, téléphone, IBAN, personnummer) ;
- les faits sans provenance datée dans socle/ et pays/ ;
- les termes d'une liste privée, si INFOS_MOBILITE_DENYLIST pointe vers elle.

La sortie donne fichier, ligne et catégorie, jamais le texte trouvé.
Codes de sortie : 0 aucun constat, 1 au moins un constat, 2 erreur d'usage.
Bibliothèque standard seulement.
"""
import argparse
import datetime
import os
import re
import sys
import unicodedata
from pathlib import Path, PurePosixPath

DENYLIST_ENV = "INFOS_MOBILITE_DENYLIST"

# Chemins relatifs à la racine, au format POSIX. Un chemin finissant par « / »
# exclut tout le dossier.
EXCLUDED = ("tests/fixtures/", "LICENSE")
SKIPPED_DIRS = {".git", "__pycache__"}

# Dossiers où chaque élément de liste est un fait qui porte sa provenance.
SOURCED_DIRS = ("socle", "pays")
# Le modèle de page pays n'a que des rubriques vides : pas de provenance.
SOURCE_EXEMPT = {"pays/_modele.md"}

GENERIC = {
    "adresse mail": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    "téléphone": re.compile(
        r"(?<![\w+])(?:\+33\s?|0)[1-9](?:[ .-]?\d{2}){4}(?!\w)"  # France
        r"|(?<![\w+])\+(?:\d[ .-]?){8,14}\d(?!\w)"  # international
    ),
    "IBAN": re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}\b"),
    "personnummer": re.compile(r"\b\d{6,8}[-+]\d{4}\b"),
}

ORIGINS = ("public", "loi", "cesi-interne", "pratique-campus", "retour-experience")
TAG = re.compile(
    r"\(source : .+?, vérifié le (\d{4}-\d{2}-\d{2}) ; origine : (?:"
    + "|".join(ORIGINS)
    + r")\)"
)
LIST_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+")
QUOTE_PREFIX = re.compile(r"^\s*(?:>\s?)+")
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^\s*#")

# Lettres que la décomposition NFKD ne ramène pas à une lettre de base.
FOLD = str.maketrans({"ø": "o", "æ": "ae", "œ": "oe", "ß": "ss", "ł": "l",
                      "đ": "d", "ð": "d", "þ": "th", "ı": "i"})


def norm(text):
    """Minuscules sans accents, pour comparer sans casse ni diacritiques."""
    text = text.casefold().translate(FOLD)
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def load_denylist(path):
    """Une entrée par ligne « - terme » ; le reste du fichier est ignoré."""
    terms = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line.startswith("- "):
                term = " ".join(norm(line[2:].strip("` ")).split())
                if term:
                    terms.append(term)
    return terms


def term_pattern(term):
    """Mot entier ; les espaces du terme acceptent tout blanc, retour à la ligne compris."""
    words = [re.escape(w) for w in term.split()]
    return re.compile(r"(?<!\w)" + r"\s+".join(words) + r"(?!\w)")


def is_excluded(rel):
    for entry in EXCLUDED:
        if entry.endswith("/"):
            if rel.startswith(entry):
                return True
        elif rel == entry:
            return True
    return False


def iter_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIPPED_DIRS)
        for name in sorted(filenames):
            path = Path(dirpath) / name
            rel = PurePosixPath(path.relative_to(root)).as_posix()
            if not is_excluded(rel):
                yield path, rel


def list_items(lines):
    """Rend (numéro de ligne, texte) pour chaque élément de liste, lignes de suite comprises.

    Les blocs de code sont ignorés ; un encadré (« > ») est lu comme du texte.
    """
    items = []
    current = None
    in_fence = False
    for number, raw in enumerate(lines, 1):
        if FENCE.match(raw):
            in_fence = not in_fence
            current = None
            continue
        if in_fence:
            continue
        line = QUOTE_PREFIX.sub("", raw)
        if LIST_ITEM.match(line):
            current = [number, line.strip()]
            items.append(current)
        elif current is not None and line.strip() and not HEADING.match(line):
            # Ligne de suite, indentée ou non (continuation paresseuse du Markdown).
            current[1] += " " + line.strip()
        else:
            current = None
    return [tuple(item) for item in items]


def provenance_problem(text, today):
    """None si l'élément porte une provenance valide, sinon la raison."""
    text = text.replace(" ", " ").replace(" ", " ")
    match = TAG.search(text)
    if not match:
        return "fait sans source datée"
    try:
        checked = datetime.date.fromisoformat(match.group(1))
    except ValueError:
        return "date de vérification invalide"
    if checked > today:
        return "date de vérification dans le futur"
    return None


def check(root, deny, today):
    """Rend la liste des constats (chemin, ligne, catégorie)."""
    findings = []
    patterns = [term_pattern(t) for t in deny]
    for path, rel in iter_files(root):
        if any(p.search(norm(rel)) for p in patterns):
            # Le chemin lui-même contiendrait le terme : on ne l'affiche pas.
            masked = sum(1 for f in findings if f[0].startswith("<chemin masqué")) + 1
            findings.append((f"<chemin masqué {masked}>", 0, "nom bloqué dans un nom de fichier"))
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            findings.append((rel, 0, "fichier illisible en UTF-8, à vérifier à la main"))
            continue
        lines = content.splitlines()
        for number, line in enumerate(lines, 1):
            for name, rx in GENERIC.items():
                if rx.search(line):
                    findings.append((rel, number, name))
        if patterns:
            normalized = norm(content)
            # norm() change la longueur des lignes, pas leur nombre.
            for pattern in patterns:
                for match in pattern.finditer(normalized):
                    number = normalized.count("\n", 0, match.start()) + 1
                    findings.append((rel, number, "nom bloqué"))
        top = rel.split("/", 1)[0]
        if top in SOURCED_DIRS and rel.endswith(".md") and rel not in SOURCE_EXEMPT:
            for number, text in list_items(lines):
                problem = provenance_problem(text, today)
                if problem:
                    findings.append((rel, number, problem))
    return sorted(set(findings))


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Contrôle avant publication : refuse toute donnée personnelle "
        "et tout fait sans provenance datée. Code 0 si propre, 1 sur constat, 2 sur erreur.",
        epilog=f"Liste privée : exporter {DENYLIST_ENV}=/chemin/hors/depot, "
        "une entrée par ligne « - terme ». Exclus : " + ", ".join(EXCLUDED) + ".",
    )
    parser.add_argument("root", nargs="?", default=".", help="racine du dépôt (défaut : .)")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    root = Path(args.root)
    if not root.is_dir():
        print(f"erreur : {root} n'est pas un dossier", file=sys.stderr)
        return 2
    deny = []
    denylist = os.environ.get(DENYLIST_ENV)
    if denylist:
        try:
            deny = load_denylist(denylist)
        except (OSError, UnicodeDecodeError) as error:
            print(f"erreur : liste privée illisible ({error.__class__.__name__})", file=sys.stderr)
            return 2
        print(f"liste privée : {len(deny)} terme(s)")
    findings = check(root, deny, datetime.date.today())
    for rel, number, category in findings:
        print(f"{rel}:{number}: {category}")
    print(f"{len(findings)} constat(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
