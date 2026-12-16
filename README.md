# infos-mobilite-fisa

Infos administratives et pratiques pour préparer sa mobilité internationale d'apprenti FISA au CESI, à lire avec son agent IA.

Le dépôt rassemble les règles et les démarches de la mobilité : cadre, convention, contrat d'apprentissage, protection sociale, assurances, financement, logement, vie pratique et pages pays. Chaque fait indique sa source, la date à laquelle il a été vérifié et son origine (texte public, loi, document interne du CESI, pratique constatée au campus, retour d'expérience). Le dépôt donne des règles et une méthode. La décision reste la tienne, et le référent mobilité reste ton interlocuteur.

Le contenu arrive ticket par ticket. Pour l'instant, le dépôt contient son squelette et son contrôle.

## L'ouvrir avec Claude Code

```sh
git clone https://github.com/VictorLabeille/infos-mobilite-fisa.git
cd infos-mobilite-fisa
claude
```

Depuis la version 2.1.277, Claude Code lit `AGENTS.md` tout seul à l'ouverture. Pose ta question directement.

## L'ouvrir avec Hermes

Clone le dépôt comme ci-dessus et lance Hermes depuis le dossier `infos-mobilite-fisa`. Un skill à installer dans Hermes, pour interroger le guide depuis n'importe quelle conversation, arrivera plus tard.

## Contribuer

Une correction passe par une pull request. Avant de l'ouvrir, lance le contrôle :

```sh
python -m unittest discover -s tests
python scripts/check_public.py .
```

Le contrôle refuse toute donnée personnelle (adresse mail, téléphone, IBAN, personnummer) et tout fait sans source datée. La CI le relance sur chaque pull request.

## Avertissement

Rédigé avec une IA, relu par le mainteneur. Vérifie toujours la source et sa date.

## Licence

Le contenu est sous licence [CC BY 4.0](LICENSE). Tu peux le réutiliser et l'adapter en citant le dépôt.
