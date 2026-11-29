# Journal des itérations

## Indicateurs

| Itération | Dates                   | Capacité prévue (j idéaux) | Stories terminées          | Jours idéaux terminés | pj de développement réels | Vélocité | Tests | Tests en échec |
| --------- | ----------------------- | -------------------------- | -------------------------- | --------------------- | ------------------------- | -------- | ----- | -------------- |
| 1         | 23/11 – 29/11 (prév. 04/12) | 6,3                    | US-01, US-02, US-03, US-04 | 6,3                   | 7,0                       | 0,90     | 28    | 0              |
| 2         | 07/12 – 18/12           | 6,3                        |                            |                       |                           |          |       |                |
| 3         | 04/01 – 15/01           | 6,3                        |                            |                       |                           |          |       |                |
| 4         | 18/01 – 22/01           | 2,1                        |                            |                       |                           |          |       |                |

La vélocité de départ est une hypothèse (0,7). Les valeurs sont remplies par le tracker à la fin de chaque itération.

## Itération 1 (23/11 – 29/11, prévue jusqu'au 04/12)

Stories prévues : US-01, US-02, US-03, US-04, plus TI-01 à TI-03. Capacité : 6,3 j idéaux.
La colonne « Temps réel » (en jours) est remplie par chacun à la fin de chaque session. Sara (tracker) la somme pour calculer la vélocité.

| ID  | Story | Tâche                                                                                                | Responsable | Dates         | Estimation (j) | Temps réel (j) | Statut   |
| --- | ----- | ---------------------------------------------------------------------------------------------------- | ----------- | ------------- | -------------- | -------------- | -------- |
| T01 | TI-02 | Outillage : lancement unique des tests, flake8, structure de `tests/`                                | Zakariae    | 23/11 – 24/11 | 0,4            | 0,4            | Terminée |
| T02 | TI-01 | `modele.py` : classes Offre, Diplome, TypeDiplome (4 types par défaut), avec leurs tests             | Ayoub       | 23/11 – 25/11 | 0,6            | 0,7            | Terminée |
| T03 | US-01 | `main.py` : REPL, lecture d'un fichier, `EXIT`, `HELP`, fin de saisie, fichier introuvable           | Zakariae    | 25/11 – 29/11 | 0,7            | 0,8            | Terminée |
| T04 | US-01 | `interpreteur.py` : découpe d'une ligne, commentaires, lignes vides, choix de la commande            | Zakariae    | 25/11 – 27/11 | 0,5            | 0,5            | Terminée |
| T05 | US-01 | Tests unitaires et scénarios US-01 (`test_main.py`, `test_interpreteur.py`)                          | Sara        | 28/11 – 29/11 | 0,3            | 0,3            | Terminée |
| T06 | US-02 | `validation.py` : mots réservés (insensible à la casse), nom d'un seul mot, casse, nom unique        | Ayoub       | 24/11 – 26/11 | 0,6            | 0,7            | Terminée |
| T07 | US-02 | `validation.py` : entiers, nombre d'arguments, `CommandError` avec rappel de syntaxe                 | Ayoub       | 24/11 – 26/11 | 0,5            | 0,5            | Terminée |
| T08 | US-02 | Commande inconnue ou pas encore disponible, format `OK` / `ERREUR` (NF-09), aucune trace d'exception | Ayoub       | 27/11 – 28/11 | 0,4            | 0,5            | Terminée |
| T09 | US-03 | `CREATE DEGREE` : types en majuscules, années et ECTS déduits, `DISPLAY TYPES` pour lister les types | Sara        | 26/11 – 28/11 | 0,5            | 0,6            | Terminée |
| T10 | US-03 | `CREATE DEGREE` : effectif, nom déjà pris, le diplôme créé devient sélectionné                       | Sara        | 26/11 – 28/11 | 0,3            | 0,3            | Terminée |
| T11 | US-03 | Tests unitaires US-03 (`test_commandes.py`, `test_modele.py`)                                        | Sara        | 28/11 – 29/11 | 0,2            | 0,3            | Terminée |
| T12 | US-04 | `SELECT DEGREE`                                                                                      | Sara        | 27/11 – 28/11 | 0,3            | 0,3            | Terminée |
| T13 | US-04 | `SELECT YEAR` selon le type du diplôme, erreur sans diplôme sélectionné                              | Zakariae    | 27/11 – 28/11 | 0,5            | 0,6            | Terminée |
| T14 | US-04 | Tests unitaires US-04 (`test_commandes.py`, `test_modele.py`)                                        | Sara        | 28/11 – 29/11 | 0,2            | 0,2            | Terminée |
| T15 | TI-03 | `README.md` : lancement, tests, flake8, version de Python                                            | Sara        | 29/11         | 0,3            | 0,3            | Terminée |
|     |       | **Total**                                                                                            |             |               | **6,3**        | **7,0**        |          |

Total estimé : Zakariae 2,1 j, Ayoub 2,1 j, Sara 2,1 j. Total réel : Zakariae 2,3 j, Ayoub 2,4 j, Sara 2,3 j (7,0 pj).

Dépendances : T01 et T02 d'abord. T03 et T04 ensemble. T08 après T04. T09, T10, T12 et T13 après T02 et T06. Les tests (T05, T11, T14) après le code de leur story.

Conception (tous ensemble, avant le code) : diagramme de classes, paquetages, objets et contraintes OCL pour RG-05, RG-06, RG-07, RG-08, RG-16 et RG-25, mis à jour dans `docs/conception/`.

Problèmes rencontrés : Gestion hétérogène des erreurs au début (exceptions vs chaînes de caractères) ; menu numéroté initial dans `main.py` remplacé par un REPL direct ; types de diplôme initialement absents à l'initialisation et sensibles à la casse.
Ajustements pour l'itération suivante : Convention `CommandError` unifiée adoptée (D-18) ; vélocité mesurée à 0,90 (> 0,70 prévu), ce qui donne une bonne marge pour l'itération 2 (`US-05` à `US-08`).

## Itération 2 (07/12 – 18/12)

- Stories prévues : US-05, US-06, US-07, US-08
- Stories terminées :
- Problèmes rencontrés :
- Ajustements pour l'itération suivante :

## Itération 3 (04/01 – 15/01)

- Stories prévues : US-10, US-11, US-13, US-12
- Stories terminées :
- Problèmes rencontrés :
- Ajustements pour l'itération suivante :

## Itération 4 (18/01 – 22/01)

- Stories prévues : US-16
- Stories terminées :
- Problèmes rencontrés :
