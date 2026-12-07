---
title: Structures de données et programmation 2
---

# Structures de données et programmation 2 <small>`TI301P`</small>

Listes chaînées (simples, ht, circulaires, doubles), piles, files, arbres
binaires, ABR et AVL, en C. Le fil rouge du module : **choisir la bonne
structure** pour un problème, **justifier son coût** (complexité), et
l'**implémenter proprement** en C, avec les bons prototypes et tous les cas
limites.

!!! warning "Programme du DE (samedi 12 décembre)"
    Listes chaînées, listes *ht*, listes circulaires ; piles et files
    (implémentations et algorithmes classiques) ; arbres binaires, ABR, AVL.
    **Hors programme** : listes doublement chaînées et tables de hachage.
    Meilleur entraînement d'après le prof : le [DE 2025-2026](annales/annale-de-2025.md).

<div class="agenda-matiere" data-module="TI301P"></div>

<div class="grid cards" markdown>

-   :material-school:{ .lg .middle } **Cours**

    ---

    Mes notes de cours, chapitre par chapitre, avec le code C de chaque opération.

    [:octicons-arrow-right-24: Notes de cours](cours/index.md)

-   :material-pencil-box-multiple:{ .lg .middle } **TD**

    ---

    Corrections des TD 1 à 5.

    [:octicons-arrow-right-24: Travaux dirigés](td/index.md)

-   :material-file-document-multiple:{ .lg .middle } **Annales**

    ---

    DE 2022 à 2025 et CC 2023, sujets officiels et corrections.

    [:octicons-arrow-right-24: Annales](annales/index.md)

-   :material-card-text:{ .lg .middle } **Fiches**

    ---

    Une fiche par chapitre et une fiche de synthèse pour le DE.

    [:octicons-arrow-right-24: Fiches](fiches/index.md)

-   :material-file-tree:{ .lg .middle } **Entraînement**

    ---

    Arbres aléatoires corrigés : parcours, facteurs d'équilibre, rotations, AVL pas à pas.

    [:octicons-arrow-right-24: S'entraîner](entrainement/index.md)

</div>

## Plan du cours

| Chapitre | Cours | TD | Fiche |
|----------|:-----:|:--:|:-----:|
| 1. Listes chaînées simples | [:material-book-open-variant:](cours/chapitre-1-listes-simples.md) | [TD 1](td/td-1-listes.md) | [:material-card-text:](fiches/fiche-listes.md) |
| Bonnes pratiques en C | [:material-book-open-variant:](cours/bonnes-pratiques-c.md) | | |
| 2. Listes avancées (ht, circulaires ; doubles hors programme) | [:material-book-open-variant:](cours/chapitre-2-listes-avancees.md) | [TD 2](td/td-2-listes-avancees.md) | [:material-card-text:](fiches/fiche-listes-avancees.md) |
| 3. Piles et files | [:material-book-open-variant:](cours/chapitre-3-piles-files.md) | [TD 3](td/td-3-piles-files.md) | [:material-card-text:](fiches/fiche-piles-files.md) |
| 4. Arbres binaires | [:material-book-open-variant:](cours/chapitre-4-arbres-binaires.md) | [TD 4](td/td-4-arbres-binaires.md) | [:material-card-text:](fiches/fiche-arbres.md) |
| 5. ABR et AVL | [:material-book-open-variant:](cours/chapitre-5-abr-avl.md) | [TD 5](td/td-5-abr-avl.md) | [:material-card-text:](fiches/fiche-avl.md) |
| Annales | | [Sujets DE](annales/index.md) · [DE 2025](annales/annale-de-2025.md) · [DE 2024](annales/annale-de-2024.md) · [DE 2023](annales/annale-de-2023.md) · [DE 2022](annales/annale-de-2022.md) · [CC 2023](annales/annales-cc-2023.md) | [Fiche DE](fiches/fiche-de.md) |

## Infos pratiques

- **Code** : `TI301P` (enseignant : N. Flasque)
- **Évaluation** :

    | DE | CE | Projet |
    |:--:|:--:|:------:|
    | 60 % | 20 % | 20 % |

- **DE** : 1 h 50, sans documents ni calculatrice, réponses sur le sujet, samedi 12 décembre 2026 (semaine 50).
- **CE** : 1 h (semaine 40). **Projet** : soutenances en semaine 48.
- **Volumes** : CM 6 × 2 h, TD 5 × 2 h, TP 2 h + 3 × 3 h + 1 h, projet 2 × 3 h de suivi + 3 h de soutenance.
- **Outils** : C, CLion pour les TP et le projet ; infos sur Teams et Moodle.
- **Ressources officielles** :
    - [Ateliers TI301](https://nicolas-flasque-efrei.github.io/TI-301/Ateliers/) : toutes les opérations du module, pas à pas.
    - [Sujet du projet « La forêt et la lumière »](https://nicolas-flasque-efrei.github.io/TI-301/projet/FR/).
    - [Simulateur de forêts V2](https://nicolas-flasque-efrei.github.io/TI-301/projet/depot/FR/simulateur.html) (Python, archive sur Moodle, section Projet) : mêmes règles que la partie 2, CSV au format de la partie 3 avec une colonne `feuilles` (nombre de bourgeons) en plus, lisible par `readColumn`.
- **IA générative** : conseillée pour réviser (fiches, quiz, explications), déconseillée pour obtenir des corrigés bruts, **interdite en projet** pour générer du code qu'on ne comprend pas. Détails dans [Bonnes pratiques](cours/bonnes-pratiques-c.md#ia-generatives-ce-que-dit-le-module).
- **Ressources officielles** : dans `pdf/ti301/` (local, non publié)
