---
title: "Annale — DE 2025-2026"
---

# Annale — DE 2025-2026

=== "Version simplifiée"

    Sujet de N. Flasque, publié sur Moodle comme « le sujet de DE de l'an dernier,
    un très bon entraînement ». **Partie 1** questions de cours (14 pts),
    **partie 2** exercices (10 pts + 4 pts de bonus). Pas de corrigé officiel : les
    corrections ci-dessous sont les miennes.

    !!! info "Programme du DE 2026-2027"
        Listes chaînées, listes *ht*, listes circulaires ; piles et files
        (implémentations et algorithmes classiques) ; arbres binaires, ABR, AVL.
        **Hors programme** : listes doublement chaînées et tables de hachage.

    !!! tip "Syntaxe"
        Le code n'a pas besoin de compiler, mais il doit être cohérent : pas de `.`
        à la place de `->`, pas d'étoile oubliée. Un `;` manquant n'est pas pénalisé.

    ## Partie 1 — Questions de cours

    ### Listes

    **1.1)** Donner les structures d'une `t_ht_list`.

    ??? success "Correction"
        ```c
        typedef struct s_cell
        {
            int value;
            struct s_cell *next;
        } t_cell;

        typedef struct s_ht_list
        {
            t_cell *head;
            t_cell *tail;
        } t_ht_list;
        ```

    **1.2)** Cette fonction compile et ne plante pas, mais n'ajoute rien. Deux causes ?

    ```c
    void addHeadStd(t_std_list list, int val)
    {
        t_cell new;
        new.value = val;
        new.next = list.head;
        list.head = &new;
        return;
    }
    ```

    ??? success "Correction"
        1. **La liste est passée par valeur** : `list.head = &new` modifie une
           **copie**. La liste de l'appelant garde son ancienne tête. Il faut
           `t_std_list *p_list` et `p_list->head = ...`.
        2. **La cellule est une variable locale** : `new` vit sur la pile de la
           fonction et **disparaît** au `return`. Même avec un pointeur, la tête
           pointerait sur une zone libérée. Il faut un `malloc` (ou `createCell`).

        ```c
        void addHeadStd(t_std_list *p_list, int val)
        {
            t_cell *new = (t_cell *)malloc(sizeof(t_cell));
            new->value = val;
            new->next = p_list->head;
            p_list->head = new;
        }
        ```

    ### Piles et files

    **1.3)** Compléter la structure d'une pile en tableau statique (50 valeurs max).

    ??? success "Correction"
        ```c
        #define TAILLE_MAX 50

        typedef struct s_stack
        {
            int values[TAILLE_MAX];    /* tableau */
            int nbElts;                /* indice pour la pile : nombre d'éléments */
        } t_stack;
        ```
        `nbElts` sert à la fois de compteur et d'indice de la **prochaine case
        libre** ; le sommet est en `values[nbElts - 1]`.

    **1.4)** Écrire `isFullStack()`.

    ??? success "Correction"
        ```c
        int isFullStack(t_stack s)
        {
            return s.nbElts == TAILLE_MAX;
        }
        ```
        Par valeur : on lit seulement, on ne modifie pas la pile.

    **1.5)** Écrire `push()` / `empiler()`.

    ??? success "Correction"
        ```c
        void push(t_stack *p_s, int val)
        {
            if (isFullStack(*p_s))
            {
                printf("Pile pleine\n");
                return;
            }
            p_s->values[p_s->nbElts] = val;
            p_s->nbElts++;
        }
        ```
        Pointeur obligatoire : on modifie `values` et `nbElts`. Et on teste
        **avant** d'écrire, sinon on déborde du tableau.

    **1.6)** Quel type de liste chaînée est le mieux adapté pour une file ?

    ??? success "Correction"
        La **liste *ht*** (*head and tail*). On enfile en fin grâce à `tail` et on
        défile en tête grâce à `head` : les deux en $O(1)$. Avec une liste simple,
        enfiler demanderait de parcourir toute la liste ($O(N)$).

    ### Arbres

    **1.7)** Définition de la hauteur d'un arbre binaire ?

    ??? success "Correction"
        Le nombre d'**arêtes** du plus long chemin de la racine à une feuille. Une
        feuille a une hauteur 0, un arbre vide −1 (convention du cours). Autrement
        dit : $h(\text{nœud}) = 1 + \max(h(\text{gauche}), h(\text{droite}))$.

    **1.8)** Quelle structure annexe pour le parcours en largeur ? Comment s'en sert-on ?

    ??? success "Correction"
        Une **file**. On enfile la racine ; puis tant que la file n'est pas vide, on
        défile un nœud, on l'affiche, et on enfile ses fils (gauche puis droit). La
        file étant FIFO, on traite tous les nœuds d'un niveau avant ceux du niveau
        suivant.

    **1.9)** Écrire le parcours postfixe (types `t_node *` et `t_tree`).

    ??? success "Correction"
        ```c
        void postfixNode(t_node *pn)
        {
            if (pn == NULL)
            {
                return;
            }
            postfixNode(pn->left);
            postfixNode(pn->right);
            printf("%d ", pn->value);
        }

        void postfixTree(t_tree t)
        {
            postfixNode(t.root);
        }
        ```

    **1.10)** Définition d'un ABR ?

    ??? success "Correction"
        Un arbre binaire où, pour **chaque** nœud, **toutes** les valeurs du
        sous-arbre gauche sont inférieures à la sienne et **toutes** celles du
        sous-arbre droit supérieures (ou égales, selon la convention choisie pour
        les doublons). Pas seulement ses deux fils : tout le sous-arbre.

    Pour la suite, l'arbre :

    ```text
                8
              /   \
             3     10
            / \      \
           1   6      14
              / \    /
             4   7  13
              \
               5
    ```

    **1.11)** Facteurs d'équilibrage de tous les nœuds.

    ??? success "Correction"
        $BF = h(\text{gauche}) - h(\text{droite})$, avec $h(\text{vide}) = -1$.

        | Nœud | 1 | 5 | 7 | 13 | 4 | 14 | 6 | 10 | 3 | 8 |
        |------|---|---|---|----|---|----|---|----|---|---|
        | Hauteur | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 4 |
        | BF | 0 | 0 | 0 | 0 | **−1** | **+1** | **+1** | **−2** | **−2** | **+1** |

        ```text
                    8 (+1)
                  /        \
              3 (-2)       10 (-2)
              /    \           \
          1 (0)   6 (+1)       14 (+1)
                  /    \       /
              4 (-1)  7 (0)  13 (0)
                  \
                  5 (0)
        ```
        Deux nœuds déséquilibrés ($|BF| = 2$) : 3 et 10. Ce n'est pas un AVL.

    **1.12)** Rotation gauche sur le nœud 3 : dessiner le résultat.

    ??? success "Correction"
        Le fils **droit** de 3 (6) monte, 3 devient son fils gauche, et l'ancien
        fils gauche de 6 (le sous-arbre 4-5) devient le fils droit de 3.
        ```text
                  8
                /   \
               6     10
              / \      \
             3   7      14
            / \        /
           1   4      13
                \
                 5
        ```

    **1.13 à 1.15)** BF de 3, 6 et 8 après la rotation ?

    ??? success "Correction"
        | Nœud | h(gauche) | h(droite) | BF |
        |------|:---------:|:---------:|:--:|
        | 3 | 0 (le 1) | 1 (le 4-5) | **−1** |
        | 6 | 2 (le 3) | 0 (le 7) | **+2** |
        | 8 | 3 (le 6) | 2 (le 10) | **+1** |

        Le piège : une rotation **gauche** sur un nœud de BF −2 dont le fils droit a
        un BF **+1** ne rééquilibre pas, elle déplace le problème (6 passe à +2).
        C'est le cas **droite-gauche** : il fallait d'abord une rotation droite sur 6,
        puis la rotation gauche sur 3.

    **1.16)** Écrire la rotation gauche (renvoie un `t_node *`).

    ??? success "Correction"
        ```c
        t_node *rotateLeft(t_node *pn)
        {
            t_node *newRoot = pn->right;     /* le fils droit monte */
            pn->right = newRoot->left;       /* son sous-arbre gauche passe à droite de pn */
            newRoot->left = pn;              /* pn descend à gauche */
            return newRoot;
        }
        ```
        Utilisation : `p->left = rotateLeft(p->left);` (le parent doit repointer
        sur la nouvelle racine du sous-arbre). Si on stocke les hauteurs, on met à
        jour `pn` **puis** `newRoot`.

    **1.17)** Parcours de l'arbre **avant** la rotation.

    ??? success "Correction"
        | Parcours | Résultat |
        |----------|----------|
        | Infixe | 1 3 4 5 6 7 8 10 13 14 |
        | Postfixe | 1 5 4 7 6 3 13 14 10 8 |
        | Largeur | 8 3 10 1 6 14 4 7 13 5 |
        | Préfixe | 8 3 1 6 4 5 7 10 14 13 |

        L'infixe est trié : c'est bien un ABR (mais pas un AVL).

    ## Partie 2 — Exercices

    ### Listes : `concat()`

    **2.1)** Concaténer deux listes *ht* sans recopier les valeurs.

    ??? success "Correction"
        On raccroche la première cellule de `liste2` derrière la dernière de
        `liste1` : $O(1)$, grâce à `tail`.
        ```c
        void concat(t_ht_list *p_l1, t_ht_list *p_l2)
        {
            if (p_l2->head == NULL)          /* rien à ajouter */
            {
                return;
            }
            if (p_l1->head == NULL)          /* liste1 vide : elle devient liste2 */
            {
                p_l1->head = p_l2->head;
            }
            else
            {
                p_l1->tail->next = p_l2->head;
            }
            p_l1->tail = p_l2->tail;
            p_l2->head = NULL;               /* liste2 ne partage plus les cellules */
            p_l2->tail = NULL;
        }
        ```
        Les deux cas vides sont là où on perd des points : `p_l1->tail->next` sur une
        liste vide, c'est un segfault.

    ### Piles et files : le calcul en notation polonaise inverse

    File `F` : `5 1 2 + 4 * + 13 -` (on défile par la gauche). Un nombre est empilé ;
    un opérateur dépile `A` puis `B` et empile `B op A`.

    **Q1)** Résultat du calcul ?

    ??? success "Correction"
        | Défilé | Action | Pile (sommet à droite) |
        |--------|--------|------------------------|
        | 5 | empile | 5 |
        | 1 | empile | 5 1 |
        | 2 | empile | 5 1 2 |
        | + | 1 + 2 | 5 3 |
        | 4 | empile | 5 3 4 |
        | * | 3 × 4 | 5 12 |
        | + | 5 + 12 | 17 |
        | 13 | empile | 17 13 |
        | − | 17 − 13 | 4 |

        Résultat : **4**. Attention à l'ordre : `B op A`, donc 17 − 13 et pas 13 − 17.

    **Q2)** Causes d'erreur possibles ?

    ??? success "Correction"
        - Un opérateur arrive alors que la pile contient **moins de 2 valeurs**
          (ex. `5 +`) : on ne peut pas dépiler A et B.
        - À la fin, la pile ne contient **pas exactement une** valeur : 0 (file vide)
          ou plusieurs (ex. `5 3`, il manque un opérateur).
        - Le résultat ne tient pas dans un `char` (dépassement, ex. `100 100 *`).

    **Q3)** Compléter `calcule()`.

    ??? success "Correction"
        ```c
        char calcule(t_queue F)
        {
            t_stack P = createStack();
            char c;
            char A, B, res;

            while (isQueueEmpty(F) == 0)
            {
                c = dequeue(&F);
                if (isNumber(c))
                {
                    push(&P, c);
                }
                else
                {
                    if (stackLength(P) < 2)      /* calcul impossible */
                    {
                        return 0;
                    }
                    A = pop(&P);
                    B = pop(&P);
                    push(&P, calculateOne(B, A, c));
                }
            }

            if (stackLength(P) == 1)
            {
                res = pop(&P);
                printf("Resultat : %c\n", res);
                return 1;
            }
            else
            {
                return 0;
            }
        }
        ```
        `dequeue(&F)` avec `&` : la fonction attend un `t_queue *`. Le test
        `stackLength(P) < 2` correspond au « tant que le calcul est possible » de
        l'algorithme.

    ### Files d'attente : `copyQueue()`

    **2.2)** Créer `F2`, copie de `F1` (non vide, numéros tous différents), avec
    seulement `createEmptyQueue`, `enqueue` et `dequeue`.

    ??? success "Correction"
        Pas de `isEmptyQueue` ! L'astuce : `commande_1` sert de **marqueur**. On la
        remet en fin de `F1`, puis on fait tourner la file. Quand on la redéfile, on
        a fait le tour (d'où « chaque commande a un numéro différent »).
        ```c
        t_queue copyQueue(t_queue F1)
        {
            int commande_1 = dequeue(&F1);
            t_queue F2 = createEmptyQueue();
            enqueue(&F2, commande_1);
            enqueue(&F1, commande_1);        /* marqueur de fin de tour */

            int c = dequeue(&F1);
            while (c != commande_1)
            {
                enqueue(&F2, c);             /* dans la copie */
                enqueue(&F1, c);             /* et on le remet dans F1 */
                c = dequeue(&F1);
            }
            enqueue(&F1, commande_1);        /* on ne perd pas la commande 1 */
            return F2;
        }
        ```
        Déroulé avec `F1 = [a, b, c]` : `F2` reçoit a, b, c dans l'ordre ; on
        s'arrête en redéfilant a. `F1` garde toutes les commandes (a se retrouve en
        fin, ce qui ne change rien ici : `F1` est une copie locale, passée par valeur).

    ### Arbres : `transformerArbre()`

    Arbre **strict** (0 ou 2 fils). Pour chaque nœud interne : fils gauche = min,
    père = médiane, fils droit = max. `trier3(int *min, int *med, int *max)` est
    fourni.

    **2.3)** Compléter la fonction récursive.

    ??? success "Correction"
        ```c
        void transformerArbre(t_node *node)
        {
            /* 1. Cas de base : arbre vide ou feuille */
            if (node == NULL || node->left == NULL)
            {
                return;
            }

            /* 2. Les sous-arbres d'abord (postfixe) */
            transformerArbre(node->left);
            transformerArbre(node->right);

            /* 3. Le nœud courant */
            trier3(&node->left->value, &node->value, &node->right->value);
        }
        ```
        - Arbre strict : si `left` est `NULL`, `right` l'est aussi, c'est une feuille.
        - `trier3` attend des `int *` : `&node->left->value` est l'**adresse** du champ
          `value` du fils gauche (`->` est prioritaire sur `&`).

    **2.4)** L'arbre obtenu est-il un ABR ?

    ??? success "Correction"
        **Non, pas forcément.** Chaque nœud est ordonné par rapport à ses **deux fils
        seulement**, pas par rapport à tout son sous-arbre. Et le traitement du père,
        fait après celui des fils, peut changer la valeur d'un fils.

        Contre-exemple : racine 5, fils gauche 1 (fils 10 et 20), fils droit 2
        (fils 3 et 4). Après transformation :
        ```text
                 5
               /   \
              3     10
             / \   /  \
            1  20 2    4
        ```
        20 est dans le sous-arbre **gauche** de 5 : ce n'est pas un ABR.

    ### Synthèse : chemins complets (codage de Huffman)

    Chaque nœud stocke sa valeur (un caractère) et son chemin depuis la racine en
    `0` (gauche) et `1` (droite), dans une chaîne de 10 caractères. La racine a un
    chemin vide.

    **2.5)** Définir `t_h_node` et `t_h_tree`.

    ??? success "Correction"
        ```c
        typedef struct s_h_node
        {
            char value;
            char code[10];
            struct s_h_node *left, *right;
        } t_h_node;

        typedef struct s_h_tree
        {
            t_h_node *root;
        } t_h_tree;
        ```
        10 caractères dont le `'\0'` final : profondeur maximale 9.

    **2.6)** Écrire `void codeChemin(t_h_node *p_node, char *code);` (le sujet écrit
    `t_ht_node`, c'est une coquille). Appel initial : `codeChemin(tree.root, "");`.

    ??? success "Correction"
        ```c
        void codeChemin(t_h_node *p_node, char *code)
        {
            if (p_node == NULL)
            {
                return;
            }
            strcpy(p_node->code, code);          /* le chemin de ce nœud */

            char gauche[10], droite[10];
            strcpy(gauche, code);
            strcpy(droite, code);
            codeChemin(p_node->left, ajoute0(gauche));
            codeChemin(p_node->right, ajoute1(droite));
        }
        ```
        On travaille sur des **copies** (`gauche`, `droite`) : si `ajoute0` modifie
        la chaîne qu'on lui donne, le code du fils gauche ne doit pas déborder sur
        celui du fils droit. Et on ne peut pas écrire dans `""`, une chaîne
        constante.

    ### Bonus : la fonction mystère

    **2.7) Version 1.** Que fait `mystere(a_list, a, b)` ?

    ??? success "Correction"
        Un **parcours en largeur** du graphe à partir du sommet `a`, avec une file.
        `tag` marque les sommets déjà découverts pour ne pas tourner en rond. Elle
        renvoie **1 s'il existe un chemin de `a` à `b`**, 0 sinon (`b` accessible
        depuis `a`).

    **2.8) Version 2.** Avec `pr`, la pile `res_s` et la file `res_q` ?

    ??? success "Correction"
        `pr[d] = c` retient d'où on vient (le **prédécesseur** de chaque sommet
        découvert). Quand on atteint `b`, on remonte `b → pr[b] → … → a` en empilant ;
        la pile **inverse** l'ordre, et on la vide dans `res_q`.

        Elle renvoie donc le **chemin de `a` à `b`**, dans l'ordre a … b, et comme
        c'est un parcours en largeur, c'est un **plus court chemin** (le moins
        d'arêtes possible). Si `b` est inaccessible, la file renvoyée est vide.

=== "Version papier"

    Sujet du DE 2025-2026 (N. Flasque), tel que publié sur Moodle.

    [![DE 2025-2026, p. 1/18](papier/de2025/de2025-p01.jpg){ loading=lazy .papier }](papier/de2025/de2025-p01.jpg)
    <p class="papier-legende">DE 2025-2026, p. 1/18</p>

    [![DE 2025-2026, p. 2/18](papier/de2025/de2025-p02.jpg){ loading=lazy .papier }](papier/de2025/de2025-p02.jpg)
    <p class="papier-legende">DE 2025-2026, p. 2/18</p>

    [![DE 2025-2026, p. 3/18](papier/de2025/de2025-p03.jpg){ loading=lazy .papier }](papier/de2025/de2025-p03.jpg)
    <p class="papier-legende">DE 2025-2026, p. 3/18</p>

    [![DE 2025-2026, p. 4/18](papier/de2025/de2025-p04.jpg){ loading=lazy .papier }](papier/de2025/de2025-p04.jpg)
    <p class="papier-legende">DE 2025-2026, p. 4/18</p>

    [![DE 2025-2026, p. 5/18](papier/de2025/de2025-p05.jpg){ loading=lazy .papier }](papier/de2025/de2025-p05.jpg)
    <p class="papier-legende">DE 2025-2026, p. 5/18</p>

    [![DE 2025-2026, p. 6/18](papier/de2025/de2025-p06.jpg){ loading=lazy .papier }](papier/de2025/de2025-p06.jpg)
    <p class="papier-legende">DE 2025-2026, p. 6/18</p>

    [![DE 2025-2026, p. 7/18](papier/de2025/de2025-p07.jpg){ loading=lazy .papier }](papier/de2025/de2025-p07.jpg)
    <p class="papier-legende">DE 2025-2026, p. 7/18</p>

    [![DE 2025-2026, p. 8/18](papier/de2025/de2025-p08.jpg){ loading=lazy .papier }](papier/de2025/de2025-p08.jpg)
    <p class="papier-legende">DE 2025-2026, p. 8/18</p>

    [![DE 2025-2026, p. 9/18](papier/de2025/de2025-p09.jpg){ loading=lazy .papier }](papier/de2025/de2025-p09.jpg)
    <p class="papier-legende">DE 2025-2026, p. 9/18</p>

    [![DE 2025-2026, p. 10/18](papier/de2025/de2025-p10.jpg){ loading=lazy .papier }](papier/de2025/de2025-p10.jpg)
    <p class="papier-legende">DE 2025-2026, p. 10/18</p>

    [![DE 2025-2026, p. 11/18](papier/de2025/de2025-p11.jpg){ loading=lazy .papier }](papier/de2025/de2025-p11.jpg)
    <p class="papier-legende">DE 2025-2026, p. 11/18</p>

    [![DE 2025-2026, p. 12/18](papier/de2025/de2025-p12.jpg){ loading=lazy .papier }](papier/de2025/de2025-p12.jpg)
    <p class="papier-legende">DE 2025-2026, p. 12/18</p>

    [![DE 2025-2026, p. 13/18](papier/de2025/de2025-p13.jpg){ loading=lazy .papier }](papier/de2025/de2025-p13.jpg)
    <p class="papier-legende">DE 2025-2026, p. 13/18</p>

    [![DE 2025-2026, p. 14/18](papier/de2025/de2025-p14.jpg){ loading=lazy .papier }](papier/de2025/de2025-p14.jpg)
    <p class="papier-legende">DE 2025-2026, p. 14/18</p>

    [![DE 2025-2026, p. 15/18](papier/de2025/de2025-p15.jpg){ loading=lazy .papier }](papier/de2025/de2025-p15.jpg)
    <p class="papier-legende">DE 2025-2026, p. 15/18</p>

    [![DE 2025-2026, p. 16/18](papier/de2025/de2025-p16.jpg){ loading=lazy .papier }](papier/de2025/de2025-p16.jpg)
    <p class="papier-legende">DE 2025-2026, p. 16/18</p>

    [![DE 2025-2026, p. 17/18](papier/de2025/de2025-p17.jpg){ loading=lazy .papier }](papier/de2025/de2025-p17.jpg)
    <p class="papier-legende">DE 2025-2026, p. 17/18</p>

    [![DE 2025-2026, p. 18/18](papier/de2025/de2025-p18.jpg){ loading=lazy .papier }](papier/de2025/de2025-p18.jpg)
    <p class="papier-legende">DE 2025-2026, p. 18/18</p>
