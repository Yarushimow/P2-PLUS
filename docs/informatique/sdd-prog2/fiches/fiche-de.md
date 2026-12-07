---
title: "Fiche DE — Tout le module"
---

# Fiche DE — Tout le module en une page

DE du **12 décembre 2026** : 1 h 50, sans documents ni calculatrice, 60 % de la
note. Programme officiel : listes chaînées, listes *ht*, listes circulaires ;
piles et files ; arbres binaires, ABR, AVL. **Hors programme** : listes doublement
chaînées et tables de hachage. Meilleur entraînement : le
[DE 2025-2026](../annales/annale-de-2025.md), puis 2024, 2023, 2022 dans les
[Annales](../annales/index.md).

!!! info "La structure du sujet, d'une année à l'autre"
    **Partie 1, cours (~14 pts)** : définitions (hauteur, ABR, arbre parfait /
    dégénéré), structures à écrire, un code faux à expliquer, BF, une rotation à
    dessiner et à coder, les 4 parcours. **Partie 2, exercices (~10 pts + bonus)** :
    une fonction de liste (`concat`, `removeTailHt`, `addHeadCirc`…), un exercice
    concret avec une pile ou une file (station-service, colis, calcul postfixé),
    une fonction récursive sur un arbre, et une fonction « mystère » à expliquer.

!!! abstract "Les 6 réflexes"
    1. **Schéma** avant le code : variables, pointeurs, `NULL`.
    2. **Prototype** : la structure est-elle modifiée ? → pointeur. Que retourne-t-on ?
    3. **Cas limites** : vide, un seul élément, en tête, en fin.
    4. **Ordre des affectations** : raccrocher avant de déplacer, avancer avant de `free`.
    5. **Récursif** : cas de base `NULL`, puis lanceur pour la structure (`.head`, `.root`).
    6. **Justifier** chaque réponse, même courte.

## Choisir un prototype

| Question | Réponse → conséquence |
|----------|-----------------------|
| La fonction modifie-t-elle `head` / `tail` / `root` / `nbElts` / `first` / `last` ? | oui → `t_… *p_…` ; non → par valeur |
| Retourne-t-elle une valeur de la structure ? | type des éléments (`int`, `char`…) |
| Un résultat oui / non ? | `int` (1 / 0) |
| Une position ? | un pointeur (`t_cell *`, `t_node *`), `NULL` si absent |
| Crée-t-elle une structure ? | retourne la structure (`t_list createList(void)`) |

| Fonction | Prototype |
|----------|-----------|
| ajout en tête / en queue | `void addHead(t_ht_list *, int);` |
| recherche | `t_cell *search(t_list, int);` |
| `pop` / `dequeue` | `int pop(t_stack *);` |
| `pop` / `dequeue` sécurisé | `t_cell *dequeue(t_queue *);` (`NULL` = vide) |
| pile en tableau pleine ? | `int isFullStack(t_stack);` |
| concaténer deux listes ht | `void concat(t_ht_list *, t_ht_list *);` |
| `top` / `isEmpty` | `int top(t_stack);` |
| hauteur, compter | `int nodeHeight(t_node *);` |
| insertion ABR | `void insertBST(t_tree *, int);` |
| rotation | `t_node *rightRotation(t_node *);` |

## Tableau des complexités

| Structure | Ajout | Retrait | Recherche |
|-----------|-------|---------|-----------|
| Liste simple | tête $O(1)$, fin $O(N)$ | tête $O(1)$, fin $O(N)$ | $O(N)$ |
| Liste ht | tête et fin $O(1)$ | tête $O(1)$, fin $O(N)$ | $O(N)$ |
| Tableau | fin $O(1)$, début $O(N)$ | fin $O(1)$, début $O(N)$ | $O(N)$ ; accès indice $O(1)$ |
| Pile / file (bonne implémentation) | $O(1)$ | $O(1)$ | — |
| ABR | $O(h)$ : de $O(\log N)$ à $O(N)$ | non traité | $O(h)$ |
| AVL | $O(\log N)$ | non traité | $O(\log N)$ |

## Les cas limites, structure par structure

| Structure | À ne pas oublier |
|-----------|------------------|
| Liste simple | liste vide ; suppression **en tête** (`prev == NULL`) |
| Liste ht | liste vide (`tail == NULL`) ; mise à jour de `tail` en fin ; `tail = NULL` quand la liste se vide |
| Circulaire | vide ; **une seule cellule** (`head == tail`, pointe sur elle-même) ; `tail->next = head` après un changement de tête |
| Pile / file | vide avant `pop` / `dequeue` ; pleine avant `push` / `enqueue` (tableau) ; `tail = NULL` quand la file se vide |
| `concat` | une des deux listes vide ; vider `liste2` après (sinon cellules partagées) |
| Arbre | arbre vide ; nœud à **un seul** fils |

## Les pièges des sujets

| Code dans le sujet | Ce qui ne va pas |
|--------------------|------------------|
| `void addHeadStd(t_std_list list, …)` | liste **par valeur** : on modifie une copie |
| `t_cell new; … list.head = &new;` | cellule **locale**, détruite au `return` : il faut `malloc` |
| `avail = 0; enqueue(q, v - avail);` | l'ordre des lignes : `avail` est remis à 0 **avant** d'être utilisé |
| `while (tmp != NULL) { prev = tmp; … }` pour l'avant-dernière | s'arrête sur la **dernière** : tester `prev->next != tail` |
| vérifier un ABR en comparant chaque nœud à ses fils | insuffisant : **tout** le sous-arbre gauche doit être plus petit |
| `if (cpt < 0)` en fin de parenthésage, boucle sans `i++` | lire le code tel qu'il est, signaler le bug |

## Questions qui tombent

??? question "« Expliquez pourquoi on utilise une liste ht pour les listes circulaires. »"
    L'ajout en tête change la première cellule : la dernière doit pointer sur
    la nouvelle. `tail` y donne accès en $O(1)$ au lieu de parcourir la liste.

??? question "« Donnez la valeur retournée par cette fonction pour… »"
    Lire le code **tel qu'il est** (le DE 2024 contenait une boucle sans `i++`)
    et le signaler. Puis dérouler à la main, en notant l'état de la pile.

??? question "« Pourquoi cette fonction, qui compile, n'ajoute rien ? »" (DE 2025)
    Deux causes à chercher systématiquement : la structure est passée **par
    valeur** (copie), et/ou la cellule est une **variable locale** au lieu d'un
    `malloc`.

??? question "« Quelle structure annexe pour le parcours en largeur ? »"
    Une **file** : on enfile la racine, puis on défile un nœud et on enfile ses
    fils. FIFO → niveau par niveau. (Préfixe en itératif : une **pile**.)

??? question "« Copier une file avec seulement enqueue / dequeue / createEmptyQueue »" (DE 2025)
    Pas de `isEmpty` : le premier élément sert de **marqueur**. On le remet en
    fin, on fait tourner la file en copiant chaque élément, on s'arrête quand on
    le redéfile.

??? question "« Résultat de ce calcul en notation postfixée ? »" (DE 2025)
    Nombre → empiler ; opérateur → dépiler A **puis** B, empiler `B op A`.
    Erreurs : moins de 2 valeurs pour un opérateur, pas exactement 1 valeur à la fin.

??? question "« BF de chaque nœud après cette rotation ? »" (DE 2025)
    Recalculer les hauteurs **après** avoir dessiné l'arbre tourné. Une rotation
    simple sur un cas droite-gauche (BF −2, fils droit +1) ne rééquilibre pas :
    le fils monté passe à +2.

??? question "« Pourquoi un pointeur dans pop / dequeue ? Comment savoir si c'est vide ? »" (DE 2022, 2023)
    Parce que l'opération **modifie** `head` (et `tail`). Vide : `head == NULL`.
    Renvoyer `t_cell *` évite la valeur spéciale ambiguë (`NULL` = vide).

??? question "« Que fait cette fonction mystère sur un graphe ? »" (DE 2025, bonus)
    File + tableau `tag` = **parcours en largeur** : chemin existe-t-il de a à b ?
    Avec un tableau des prédécesseurs + une pile pour inverser : le **plus court
    chemin** de a à b.

??? question "« Quel parcours prouve qu'un arbre est un ABR ? »"
    L'infixe : il doit être trié par ordre croissant.

??? question "« Bornes de la hauteur d'un ABR à N nœuds ? »"
    $\lfloor \log_2 N \rfloor \le h \le N - 1$ (complet / dégénéré).

??? question "« Quelle(s) opération(s) pour équilibrer cet arbre ? »"
    Nommer : « double rotation : gauche sur X puis droite sur Y », justifier
    par les BF (+2 / −1), **dessiner** l'arbre final et vérifier ses BF.

??? question "« Cet arbre peut-il venir de insertBST + équilibrage AVL ? »"
    Non s'il n'est pas AVL : la méthode garantit un AVL après chaque insertion.

## Les fiches détaillées

- [Listes chaînées simples](fiche-listes.md)
- [Listes avancées](fiche-listes-avancees.md)
- [Piles et files](fiche-piles-files.md)
- [Arbres binaires](fiche-arbres.md)
- [ABR équilibrés et AVL](fiche-avl.md)
