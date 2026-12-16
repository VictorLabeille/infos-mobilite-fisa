# AGENTS.md — infos-mobilite-fisa

Guide public, en français, pour préparer la mobilité internationale d'un apprenti FISA du CESI. Tu y réponds aux questions d'un apprenti et tu y proposes des corrections.

Les procédures complètes de réponse et de contribution arrivent avec le ticket 09 ; en attendant, applique ce fichier. Quand tu réponds, cite pour chaque fait le fichier du dépôt d'où il vient et sa provenance (source, date de vérification, origine).

## Règle d'or
Le dépôt est public et reste **générique**. Chaque ligne que tu écris parle d'une règle, d'une démarche ou d'une méthode, jamais d'une personne. Désigne les gens par leur rôle : référent mobilité, ERP, juriste CESI, RH, tuteur, apprenti. Garde hors du dépôt tout ce qui identifie quelqu'un (la personne avec qui tu parles comprise) : nom, employeur, accueil, encadrant, ville, dates, montants, projets et choix personnels, coordonnées.

## Carte
| Chemin | Contenu |
| --- | --- |
| `socle/` | tronc commun, indépendant du pays ; un fichier par sujet |
| `socle/retroplanning.md` | point d'entrée d'un apprenti qui commence : calendrier de T-12 mois au retour (T = premier jour de la mobilité), étape par étape avec qui la fait, son délai et le fichier qui la détaille ; dates fixées par le CESI, ce qui bloque quoi, deux périodes séparées, si tu commences tard, délais propres au pays |
| `socle/cadre-mi-ir.md` | cadre MI/IR : semaines exigées, fenêtre de la promo, séjour plus long, fractionnement et bourses, exigences de l'IR, accueils recevables, pièces à rendre, versions qui font foi |
| `socle/financement.md` | financement : salaire selon veille ou mise à disposition, bourse Erasmus+ via le CESI (conditions, barème par groupe de pays, forfaits voyage et inclusion, comités, dépôt, versements), OPCO, aides régionales, cumul, prêt étudiant, prime d'activité et impôts, budget prévisionnel |
| `socle/contrat-apprentissage.md` | contrat pendant la mobilité : mise en veille ou mise à disposition, effectifs, ancienneté et retour, plusieurs périodes, couvrir l'intervalle (congés payés, congés anticipés, moins de 21 ans, congé sans solde, autre accueil), absence injustifiée, congés et veille, aide à l'embauche |
| `socle/convention-fiches.md` | convention et fiches : ordre des fiches, signatures et validations, positionnement, convention quadripartite et ses exceptions, deux périodes = deux conventions, tuteur d'accueil, relecture, conventions locales et refus, aucun départ sans convention signée |
| `socle/protection-sociale.md` | protection sociale : régime en veille (UE ou hors UE, statut étudiant ou salarié local), CEAM et ses limites, accidents du travail et de trajet, cotisation subsidiaire maladie, assurance volontaire invalidité-vieillesse (conditions, délais, catégories, barème, intérêt réel), courriers à la CPAM avant et après chaque veille, plusieurs périodes, congé sans solde, mutuelle et prévoyance, mise à disposition |
| `socle/assurances.md` | assurances : exigences du CESI (RC, assistance rapatriement 24 h/24, Ariane, zones déconseillées), apports du CFA et de l'accueil, exigences Erasmus+, cartes bancaires haut de gamme (90 jours), assurance habitation des parents, assurances étudiantes et voyage, ordre de vérification avant d'acheter, conduite en cas de sinistre |
| `socle/trouver-un-accueil.md` | trouver un accueil : par où chercher (partenaires du CESI, Erasmus Intern, bureau international, EURAXESS, candidature spontanée), quand commencer, premier mail (apprenti salarié, fenêtre de présence, stage non rémunéré et financé, confidentialité), relances, ce qu'il faut obtenir de l'accueil |
| `socle/logement.md` | logement, méthode valable dans tout pays : profils et cibles, villes voisines, transports de nuit, meublé et préavis, location de courte durée au-delà de 28 nuits, signaux d'arnaque et conduite si l'on est victime ; le droit du logement d'un pays va dans sa page pays |
| `socle/vie-pratique.md` | vie pratique : pièces d'identité, passeport (première demande, délais, justificatif de domicile), visa hors UE, séjour d'un citoyen UE au-delà de 3 mois, banque et paiement (deux cartes, autorisation systématique, change, monnaie électronique, loyer en devise), téléphone (itinérance et usage raisonnable), trajet, location de voiture |
| `pays/` | une page par pays, au niveau du pays (ni ville ni établissement nommés) ; pays absent : copie `pays/_modele.md` et remplis-le |
| `pays/_modele.md` | rubriques fixes d'une page pays, avec pour chacune quoi chercher, où, et le renvoi au tronc commun |
| `pays/suede.md` | Suède : uppehållsrätt, personnummer et samordningsnummer, BankID, statut du stagiaire, CEAM et assurance Kammarkollegiet, barème Erasmus+, privatuthyrningslag et jordabalk (bail, préavis, loyer, sous-location, dépôt), plateformes, arnaques et utsatta områden, compte de base, Swish, SIM prépayée, tarif étudiant, location de voiture |
| `scripts/check_public.py` | contrôle avant publication (`--help` pour l'usage) |
| `tests/` | tests du contrôle ; `tests/fixtures/` contient de fausses données personnelles, exclues du contrôle |

## Provenance
Dans `socle/` et `pays/` (sauf `pays/_modele.md`), chaque élément de liste est un fait et se termine par sa provenance :

```
(source : <lien ou titre du document>, vérifié le AAAA-MM-JJ ; origine : public|loi|cesi-interne|pratique-campus|retour-experience)
```

- `public` : site officiel d'un organisme ; `loi` : texte de loi ou de règlement.
- `cesi-interne` : cite le titre, la date et "Moodle FISA". Résume avec tes mots ; le document reste sur Moodle.
- `pratique-campus` : écris "constaté au campus de Pau en 2026-27, à confirmer auprès du référent mobilité".
- `retour-experience` : place le fait dans un encadré (`> - …`) ; marque "à confirmer" toute déduction non confirmée.

La date est celle où tu as lu la source toi-même.

## Avant toute PR
1. Lance `python -m unittest discover -s tests` puis `python scripts/check_public.py .` à la racine.
2. Corrige chaque constat jusqu'à obtenir `0 constat(s)` et le code de sortie 0. La CI relance les deux sur la PR.
3. Ouvre la PR vers `main` ; le mainteneur relit et fusionne.
