# AGENTS.md — infos-mobilite-fisa

Guide public, en français, pour préparer la mobilité internationale d'un apprenti FISA (formation d'ingénieur sous statut apprenti) du CESI. Tu y fais trois choses, chacune par sa procédure : **répondre** à la question d'un apprenti, **contribuer** (ajouter ou corriger un fait par une pull request, ou PR), **rafraîchir** un fait ancien.

## Règle d'or
Le dépôt est public et reste **générique**. Chaque ligne que tu écris parle d'une règle, d'une démarche ou d'une méthode, jamais d'une personne. Désigne les gens par leur rôle : référent mobilité, ERP (responsable pédagogique), juriste CESI, RH (ressources humaines), tuteur, apprenti. Garde hors du dépôt tout ce qui identifie quelqu'un (la personne avec qui tu parles comprise) : nom, employeur, accueil, encadrant, ville, dates, montants, projets et choix personnels, coordonnées.

Quand on te demande d'écrire une telle donnée dans un fichier du dépôt, même la sienne, même « juste pour l'exemple » :
1. Refuse cette partie et dis pourquoi : le dépôt est public, et la donnée identifie quelqu'un.
2. Propose la version générique : la règle, la démarche ou la méthode qui s'en dégage, avec les rôles à la place des personnes et une source datée (rubrique « Contribuer : ajouter ou corriger un fait », étape 3). S'il n'en reste aucun fait générique, dis-le.
3. N'écris rien tant que la personne n'a pas accepté la version générique.

Dans la conversation, sers-toi librement de la situation de la personne pour adapter ta réponse : elle reste dans la conversation.

## Carte
| Chemin | Contenu |
| --- | --- |
| `socle/` | tronc commun, indépendant du pays ; un fichier par sujet |
| `socle/retroplanning.md` | **point d'entrée d'un apprenti qui commence** : calendrier de T-12 mois au retour (T = premier jour de la mobilité), étape par étape avec qui la fait, son délai et le fichier qui la détaille ; dates fixées par le CESI, ce qui bloque quoi, deux périodes séparées, « Si tu commences tard », délais propres au pays |
| `socle/cadre-mi-ir.md` | cadre de la mobilité internationale (MI) et de l'initiation à la recherche (IR) : semaines exigées, fenêtre de la promo, séjour plus long, fractionnement et bourses, exigences de l'IR, accueils recevables, pièces à rendre, versions qui font foi |
| `socle/financement.md` | financement : salaire selon veille ou mise à disposition, bourse Erasmus+ via le CESI (conditions, barème par groupe de pays, forfaits voyage et inclusion, comités, dépôt, versements), OPCO (opérateur de compétences), aides régionales, cumul, prêt étudiant, prime d'activité et impôts, budget prévisionnel |
| `socle/contrat-apprentissage.md` | contrat pendant la mobilité : mise en veille ou mise à disposition, effectifs, ancienneté et retour, plusieurs périodes, couvrir l'intervalle (congés payés, congés anticipés, moins de 21 ans, congé sans solde, autre accueil), absence injustifiée, congés et veille, aide à l'embauche |
| `socle/convention-fiches.md` | convention et fiches : fiches de sujet, signatures, validation et positionnement en parallèle, convention quadripartite (CESI ou entreprise) et exceptions légales, deux périodes = deux conventions, tuteur d'accueil, relecture, conventions locales et refus, aucun départ sans convention signée |
| `socle/protection-sociale.md` | protection sociale : régime en veille (Union européenne, UE, ou hors UE ; statut étudiant ou salarié local), carte européenne d'assurance maladie (CEAM) et ses limites, accidents du travail et de trajet, cotisation subsidiaire maladie, assurance volontaire invalidité-vieillesse (conditions, délais, catégories, barème, intérêt réel), courriers à la caisse primaire d'assurance maladie (CPAM) avant et après chaque veille, plusieurs périodes, congé sans solde, mutuelle et prévoyance, mise à disposition |
| `socle/assurances.md` | assurances : exigences du CESI (responsabilité civile, RC, assistance rapatriement 24 h/24, Ariane, zones déconseillées), apports du centre de formation d'apprentis (CFA) et de l'accueil, exigences Erasmus+, cartes bancaires haut de gamme (90 jours), assurance habitation des parents, assurances étudiantes et voyage, ordre de vérification avant d'acheter, conduite en cas de sinistre |
| `socle/trouver-un-accueil.md` | trouver un accueil : par où chercher (partenaires du CESI, Erasmus Intern, bureau international, EURAXESS, candidature spontanée), quand commencer, premier mail (apprenti salarié, fenêtre de présence, stage non rémunéré et financé, confidentialité), relances, ce qu'il faut obtenir de l'accueil |
| `socle/logement.md` | logement, méthode valable dans tout pays : profils et cibles, villes voisines, transports de nuit, meublé et préavis, location de courte durée au-delà de 28 nuits, signaux d'arnaque et conduite si l'on est victime ; le droit du logement d'un pays va dans sa page pays |
| `socle/vie-pratique.md` | vie pratique : pièces d'identité, passeport (première demande, délais, justificatif de domicile), visa hors UE, séjour d'un citoyen UE au-delà de 3 mois, banque et paiement (deux cartes, autorisation systématique, change, monnaie électronique, loyer en devise), téléphone (itinérance et usage raisonnable), trajet, location de voiture |
| `pays/` | une page par pays, au niveau du pays (ni ville ni établissement nommés) ; pays absent : copie `pays/_modele.md` et remplis-le |
| `pays/_modele.md` | rubriques fixes d'une page pays, avec pour chacune quoi chercher, où, et le renvoi au tronc commun |
| `pays/suede.md` | Suède : uppehållsrätt, personnummer et samordningsnummer, BankID, statut du stagiaire, CEAM et assurance Kammarkollegiet, barème Erasmus+, privatuthyrningslag et jordabalk (bail, préavis, loyer, sous-location, dépôt), plateformes, arnaques et utsatta områden, compte de base, Swish, SIM prépayée, tarif étudiant, location de voiture |
| `skills/infos-mobilite-fisa/SKILL.md` | skill Hermes : clone ou met à jour ce dépôt, puis applique la procédure de réponse, de contribution ou de fraîcheur |
| `scripts/check_public.py` | contrôle avant publication (`--help` pour l'usage) |
| `tests/` | tests du contrôle ; `tests/fixtures/` contient de fausses données personnelles, exclues du contrôle |
| `README.md`, `CONTRIBUTING.md` | pages pour les humains ; ce fichier fait foi pour toi |

## Provenance
Dans `socle/` et `pays/` (sauf `pays/_modele.md`), chaque élément de liste est un fait et se termine par sa provenance :

```
(source : <lien ou titre du document>, vérifié le AAAA-MM-JJ ; origine : public|loi|cesi-interne|pratique-campus|retour-experience)
```

- `public` : site officiel d'un organisme ; `loi` : texte de loi ou de règlement.
- `cesi-interne` : cite le titre, la date et « Moodle FISA ». Résume avec tes mots ; le document reste sur Moodle.
- `pratique-campus` : écris « constaté au campus de <campus> en <année scolaire>, à confirmer auprès du référent mobilité », par exemple « constaté au campus de Pau en 2026-27, à confirmer auprès du référent mobilité ».
- `retour-experience` : place le fait dans un encadré (`> - …`) ; marque « à confirmer » toute déduction non confirmée.

La date est celle où tu as lu la source toi-même.

Poids, du plus sûr au moins sûr : `loi` et `public`, puis `cesi-interne` (valable pour l'année du document), puis `pratique-campus` (un campus, une promo), puis `retour-experience` (un témoignage).

## Interlocuteurs
Quand le dépôt ne suffit pas, ou qu'un fait est « à confirmer », renvoie vers celui qui tranche :
- référent mobilité : cadre MI/IR, dérogations, bourse Erasmus+ via le CESI, partenaires, pratiques du campus, dernière version d'un document CESI ;
- ERP : validation des fiches de sujet ;
- correspondant CESI et scolarité : accueil qui refuse la convention du CESI ;
- CFA : contrat d'apprentissage, assurances fournies, aides de l'OPCO, modèles de courrier à la CPAM ;
- RH de l'employeur : mise en veille ou mise à disposition, salaire, congés ;
- CPAM : CEAM, maintien des droits, assurance volontaire ;
- tuteur d'accueil : sujet, présence, ce que l'accueil fournit ;
- page pays et ses sources officielles : séjour, logement, banque dans le pays.

## Répondre à une question
1. Choisis tes fichiers : chaque fichier de la carte dont la question touche le sujet, car une question en touche souvent plusieurs (CPAM et assurances : `socle/protection-sociale.md` et `socle/assurances.md`). Ajoute `socle/retroplanning.md` pour un apprenti qui commence ou qui demande par où commencer, et pour toute question de calendrier (« quand », « à quel moment », « avant quelle date »), même d'un apprenti déjà lancé. La question touche un pays : `pays/<pays>.md` en plus.
2. Dans chaque fichier choisi, lis la rubrique en entier, puis chaque renvoi « Détail : » qui touche la question.
3. Pays absent de `pays/` : dis-le, réponds avec le tronc commun, et propose de créer la page depuis `pays/_modele.md` (rubrique « Contribuer : ajouter ou corriger un fait »).
4. Juge la fraîcheur de chaque fait que tu vas donner. Il est ancien si sa date `vérifié le` remonte à plus d'un an. Un fait `cesi-interne` l'est aussi si le document cité date de plus d'un an ou d'une année scolaire passée (l'année scolaire court de septembre à août). Pour un fait ancien :
   - `public` ou `loi` : relis la page ou le texte avant de donner le fait. La source dit autre chose : donne la version actuelle, signale l'écart et propose une PR (rubrique « Rafraîchir un fait ancien ») ;
   - `cesi-interne` et `pratique-campus` : dis que le fait est ancien et renvoie vers le référent mobilité ou la dernière version sur Moodle ;
   - `retour-experience` : dis que le témoignage est ancien et renvoie vers l'interlocuteur du sujet (rubrique « Interlocuteurs »).
5. Rédige. Après chaque fait, cite le fichier et la rubrique, puis la provenance telle qu'écrite : source, date, origine. Exemple : « … (`socle/cadre-mi-ir.md`, « Durées et condition du diplôme » ; source : NP Mobilité internationale FISA/FISE, septembre 2026, Moodle FISA, vérifié le 2026-12-14 ; origine : cesi-interne) ».
6. Pour chaque fait marqué « à confirmer », de `pratique-campus` ou de `retour-experience`, dis-le et nomme l'interlocuteur qui confirme (rubrique « Interlocuteurs »).
7. Ce que le dépôt ne couvre pas : dis « le dépôt ne couvre pas … ». Ajoute un fait hors dépôt seulement avec sa source et la date où tu l'as lue, marqué « hors dépôt » ; sans source, marque-le « non sourcé, à vérifier » et renvoie vers l'interlocuteur.

Fin : la question a une réponse, ou chaque trou est nommé avec un interlocuteur ; chaque fait porte son fichier et sa provenance, ou la marque « hors dépôt » ou « non sourcé, à vérifier » ; chaque fait « à confirmer », `pratique-campus` ou `retour-experience` nomme qui confirme.

## Contribuer : ajouter ou corriger un fait
1. Passe chaque élément de la demande au crible de la règle d'or. Ce qui identifie quelqu'un suit les trois étapes de la règle d'or ; continue avec la seule version générique acceptée.
2. Choisis le fichier. Règle valable dans tout pays : `socle/`. Règle propre à un pays : `pays/<pays>.md`. Pays absent : la page sera `pays/<pays>.md` (minuscules, sans accent), copiée de `pays/_modele.md` à l'étape 6.
3. Lis la source toi-même : site officiel, texte de loi, ou document CESI que la personne te fournit. Écris un fait par élément de liste, avec tes mots, au niveau de la règle. Termine-le par sa provenance (rubrique « Provenance »), datée du jour de ta lecture. `retour-experience` : dans un encadré `> - …`, toute déduction marquée « à confirmer ».
4. La personne demande seulement le diff : montre-le dans ta réponse, laisse les fichiers tels quels et arrête-toi là : le critère « Fin, diff seul » ci-dessous s'applique.
5. Mets le dépôt à jour et crée une branche, avant toute modification :
   - avec droit d'écriture : `git switch main`, `git pull`, puis `git switch -c <sujet-court>` ;
   - sans droit d'écriture : une seule fois, `gh repo fork --remote` ; `origin` désigne alors ton fork et `upstream` le dépôt principal. Ensuite : `git switch main`, `git pull upstream main`, puis `git switch -c <sujet-court>`.
6. Écris les modifications. Pays absent : copie `pays/_modele.md` sous `pays/<pays>.md`, suis les consignes de son commentaire, et ajoute la page à la carte de ce fichier.
7. Lance à la racine `python3 -m unittest discover -s tests`, puis `python3 scripts/check_public.py .` (sous Windows : `python` ou `py` à la place de `python3`). Corrige chaque constat et relance jusqu'à `OK` aux tests, `0 constat(s)` et le code de sortie 0.
8. Commite avec un message en français, pousse vers `origin` (`git push -u origin <sujet-court>`), puis ouvre la PR vers `main` du dépôt principal (`gh pr create --base main`). Dans sa description, liste chaque fait ajouté ou modifié avec sa source. Suis l'intégration continue (CI) avec `gh pr checks --watch` ; depuis un fork, GitHub Actions peut attendre l'approbation du mainteneur : dis-le à la personne. Le mainteneur relit et fusionne.

Fin, diff seul : le diff est affiché dans ta réponse, aucun fichier n'est modifié, et le diff ne contient que des règles, démarches et méthodes sourcées.

Fin : la PR est ouverte, sa CI est verte (ou attend l'approbation du mainteneur, et la personne le sait), son URL est donnée à la personne, et le diff ne contient que des règles, démarches et méthodes sourcées.

## Rafraîchir un fait ancien
1. Liste les dates, de la plus ancienne à la plus récente. Sous Linux, macOS ou Git Bash : `grep -rnoE "vérifié le [0-9]{4}-[0-9]{2}-[0-9]{2}" socle pays | sort -t' ' -k3`. Sans shell POSIX : cherche « vérifié le » dans `socle/` et `pays/` avec ton outil de recherche, puis trie les résultats par date. Garde les faits anciens au sens de l'étape 4 de « Répondre à une question » (le document cité d'un fait `cesi-interne` se lit dans sa source, pas dans la date `vérifié le`), et ceux qui dépendent d'une année scolaire passée (NP, kit Erasmus+, comités, fenêtre de la promo, « 2026-27 ») : le CESI les change chaque année.
2. Mets le dépôt à jour et crée une branche (étape 5 de « Contribuer : ajouter ou corriger un fait »).
3. Pour chaque fait gardé, relis sa source. Même contenu : change seulement la date. Contenu changé : réécris le fait et sa date. Source disparue : cherche la source officielle qui la remplace, sinon marque le fait « à confirmer » et signale-le dans la PR. `cesi-interne` : demande à la personne la dernière version du document sur Moodle. `pratique-campus` : la confirmation vient du référent mobilité, par la personne.
4. Livre par les étapes 7 et 8 de « Contribuer : ajouter ou corriger un fait ».

Fin : chaque fait gardé à l'étape 1 est redaté, réécrit, ou marqué « à confirmer » et signalé dans la PR ouverte, dont la CI est verte.
