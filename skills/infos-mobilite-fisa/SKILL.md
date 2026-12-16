---
name: infos-mobilite-fisa
description: "Mobilité internationale d'un apprenti FISA du CESI."
version: 0.1.0
author: VictorLabeille, Hermes Agent
license: CC-BY-4.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [mobilité, cesi, fisa, apprentissage, erasmus]
---

# Guide de mobilité internationale des apprentis FISA du CESI

Le guide est le dépôt public `VictorLabeille/infos-mobilite-fisa`. Son `AGENTS.md` porte la règle d'or, la carte des fichiers et les procédures : ce skill t'y amène, et `AGENTS.md` fait foi.

## When to Use
Un apprenti FISA (formation d'ingénieur sous statut apprenti) du CESI pose une question sur sa mobilité internationale (MI) ou son initiation à la recherche (IR) : par où commencer, calendrier, cadre MI/IR, recherche d'un accueil, contrat d'apprentissage pendant la mobilité, convention et fiches, protection sociale, assurances, bourses et financement, logement, papiers, banque, téléphone, un pays de destination. Il peut aussi demander de corriger le guide, d'y ajouter un fait ou de rafraîchir un fait ancien.

## Procedure
1. Trouve le clone local du dépôt : demande à l'utilisateur s'il en a un, et où. Session non interactive, où l'utilisateur ne peut pas répondre : le dossier choisi est le dossier de travail courant, et le clone son sous-dossier `infos-mobilite-fisa` ; dis ce chemin dans ta réponse.
2. Un clone existe : `git -C "<clone>" pull --ff-only`. Pas de clone : demande à l'utilisateur dans quel dossier le créer, puis, avec `terminal` : `git clone https://github.com/VictorLabeille/infos-mobilite-fisa.git "<dossier>/infos-mobilite-fisa"`. Le clone est ce sous-dossier : cloner dans le dossier choisi lui-même échoue s'il existe déjà et n'est pas vide. Dis à l'utilisateur le chemin du clone. Garde les guillemets : le chemin peut contenir des espaces.
3. Lis en entier, avec `read_file`, le fichier `AGENTS.md` à la racine du clone.
4. Applique sa procédure « Répondre à une question » : `read_file` pour les fichiers de la carte, `search_files` pour retrouver un terme dans `socle/` et `pays/`, `web_extract` pour relire la source d'un fait d'origine `public` ou `loi` vérifié il y a plus d'un an. Pour une correction ou un ajout, applique sa procédure « Contribuer : ajouter ou corriger un fait », règle d'or comprise ; pour un fait ancien, sa procédure « Rafraîchir un fait ancien ».

Fin : la réponse suit la procédure de `AGENTS.md` jusqu'à son critère de fin.

## Pitfalls
- Dépôt pas à jour : `git pull` échoue (modifications locales, pas de réseau). Dis-le à l'utilisateur, donne la date du dernier commit lu (`git -C "<clone>" log -1 --format=%cs`) et préviens que des faits ont pu changer depuis.
- Pays absent de `pays/` : dis-le, réponds avec le tronc commun de `socle/`, et propose de créer la page depuis `pays/_modele.md`.
- Faits « à confirmer », d'origine `pratique-campus` ou `retour-experience` : présente-les comme tels et nomme l'interlocuteur qui confirme (rubrique « Interlocuteurs » de `AGENTS.md`).
- Donnée personnelle de l'utilisateur : elle sert à adapter la réponse dans la conversation, et reste hors des fichiers du dépôt.

## Verification
- Chaque fait de la réponse cite son fichier et sa provenance (source, date `vérifié le`, origine), ou porte la marque « hors dépôt » ou « non sourcé, à vérifier ».
- Chaque fait « à confirmer », d'origine `pratique-campus` ou `retour-experience`, nomme qui le confirme.
- Contribution : le critère de fin de la procédure suivie dans `AGENTS.md` est atteint (diff seul affiché, ou PR ouverte et son URL donnée).
