# Contribuer

Une correction ou un ajout passe par une pull request (PR) vers `main`. Le mainteneur relit et fusionne. Le détail de chaque procédure (répondre, contribuer, rafraîchir un fait ancien) est dans [`AGENTS.md`](AGENTS.md). Ton agent l'applique, et tu peux le lire aussi.

## Règle d'or

Le dépôt est public et reste générique. On y écrit des règles, des démarches et des méthodes, jamais ce qui concerne une personne. On désigne les gens par leur rôle : référent mobilité, ERP (responsable pédagogique), juriste CESI, RH (ressources humaines), tuteur, apprenti. Rien qui identifie quelqu'un, toi compris : nom, employeur, accueil, encadrant, ville, dates, montants, projets et choix personnels, coordonnées. Ton expérience est bienvenue sous forme de règle ou de méthode que d'autres peuvent appliquer.

## Provenance

Chaque élément de liste dans `socle/` et `pays/` (sauf `pays/_modele.md`) est un fait et se termine par sa provenance :

```
(source : <lien ou titre du document>, vérifié le AAAA-MM-JJ ; origine : public|loi|cesi-interne|pratique-campus|retour-experience)
```

La date est celle où tu as lu la source toi-même. Les cinq origines :

- `public` : site officiel d'un organisme ;
- `loi` : texte de loi ou de règlement ;
- `cesi-interne` : document du CESI sur Moodle, cité par son titre, sa date et « Moodle FISA ». Résume-le avec tes mots ; le document ne se copie pas dans le dépôt ;
- `pratique-campus` : ce qui se fait au campus, écrit « constaté au campus de <campus> en <année scolaire>, à confirmer auprès du référent mobilité » (par exemple « constaté au campus de Pau en 2026-27, à confirmer auprès du référent mobilité ») ;
- `retour-experience` : un témoignage, placé dans un encadré (`> - …`), avec « à confirmer » sur toute déduction non confirmée.

## Contrôle local

À la racine du dépôt, avec Python 3 (sous Windows : `python` ou `py` à la place de `python3`) :

```sh
python3 -m unittest discover -s tests
python3 scripts/check_public.py .
```

Le contrôle signale toute adresse mail, tout numéro de téléphone, IBAN ou personnummer (numéro d'identité suédois), et tout fait sans source datée. Corrige chaque constat jusqu'à lire `OK` aux tests et `0 constat(s)` au contrôle. `python3 scripts/check_public.py --help` donne le détail.

## Ce que fait l'intégration continue (CI)

GitHub Actions relance les tests et le contrôle à chaque push et sur chaque pull request. Le mainteneur ne fusionne pas une PR dont la CI est rouge.

## Ouvrir une pull request

1. Crée une branche depuis `main` à jour, avant toute modification. Sans droit d'écriture sur le dépôt, travaille sur un fork.
2. Fais ta modification, puis lance le contrôle local jusqu'à obtenir `OK` aux tests et `0 constat(s)`.
3. Commite avec un message en français, pousse ta branche, puis ouvre la PR vers `main`. Dans sa description, liste chaque fait ajouté ou modifié avec sa source.

## Ajouter un pays

1. Crée ta branche (étape 1 de « Ouvrir une pull request »).
2. Copie `pays/_modele.md` sous `pays/<pays>.md`, en minuscules et sans accent.
3. Suis les consignes du commentaire en tête du modèle : la page reste au niveau du pays, sans ville, région, établissement ni employeur nommés, et renvoie au tronc commun au lieu de le répéter.
4. Remplace chaque consigne en italique par des faits sourcés, puis supprime le commentaire.
5. Ajoute la page à la carte d'`AGENTS.md`, puis termine par les étapes 2 et 3 de « Ouvrir une pull request ».
