---
title: "Annale — DE du 26 novembre 2022"
---

# Annale — DE du 26 novembre 2022

=== "Version simplifiée"

    1 h 50, sans calculatrice ni documents, réponses directement sur le sujet.
    Noté sur 30 puis ramené à 20 : **2 points** par fonction à écrire, **1 point**
    pour les autres questions. Sujet de N. Flasque, corrigé officiel dans l'onglet
    **Version papier**.

    !!! warning "Le corrigé officiel a des erreurs"
        `removeTailHt()`, `isEnough()`, `someFunction()` et `isNodeBST()` y sont
        faux ou fragiles. Les corrections ci-dessous donnent la version juste et
        expliquent l'erreur : c'est exactement le genre de piège qu'on te demande
        de repérer.

    ## Question 1 — Tableau ou liste chaînée ?

    **Q1.** Quels critères pour choisir entre un tableau et une liste chaînée simple ?

    ??? success "Correction"
        | Question à se poser | Si oui |
        |---------------------|--------|
        | Connaît-on **à l'avance** le nombre de valeurs ? | tableau |
        | Accède-t-on souvent à **n'importe quel** élément (`t[i]` en $O(1)$) ? | tableau |
        | Supprime-t-on souvent des éléments ? | liste (pas de décalage) |
        | Doit-on garder les éléments **triés** (insertions au milieu) ? | liste |

        « Plus avantageux » s'entend en **complexité** : le temps de l'opération.

    ## Question 2 — Listes

    ```c
    typedef struct s_std_list
    {
        p_cell head;
    } t_std_list;

    t_std_list mylist;
    ```

    **2.a)** Que contient le champ `head` de `mylist` ?

    ??? success "Correction"
        L'**adresse de la première cellule** de la liste (`NULL` si la liste est vide).

    **2.b)** Comment connaître le nombre d'éléments de la liste ?

    ??? success "Correction"
        On **parcourt** toute la liste en comptant les cellules une à une : la seule
        information dont on dispose est l'adresse de la première.

    **2.c)** Avantages et inconvénients d'un `countElements()` **récursif** plutôt
    qu'itératif ?

    ??? success "Correction"
        - **Avantage** : le problème s'écrit simplement. Liste vide → 0 ; sinon
          1 + le nombre d'éléments de la liste qui commence à `next`.
        - **Inconvénient** : même complexité $O(N)$, mais $N$ appels de fonction
          empilés, donc plus de **mémoire** (pile d'appels) et plus de **temps**.
          Sur une très longue liste : risque de dépassement de pile.

        ```c
        int countRec(p_cell cell)
        {
            if (cell == NULL)
                return 0;
            return 1 + countRec(cell->next);
        }
        ```

    **2.d)** Schéma de la `t_ht_list` `myHtList` qui contient 6, 9, 8 et 0.

    ??? success "Correction"
        ```text
           myHtList
         ┌──────┬──────┐
         │ head │ tail │
         └──┬───┴──┬───┘
            │      └─────────────────────────────────────┐
            ▼                                            ▼
          [ 6 | @ ]──▶ [ 9 | @ ]──▶ [ 8 | @ ]──▶ [ 0 | NULL ]
        ```

    **2.e)** Complexité des opérations sur une `t_ht_list` de taille $N$.

    ??? success "Correction"
        | Opération | Prototype | Complexité |
        |-----------|-----------|:----------:|
        | Ajouter en fin | `void addTailHt(t_ht_list *, int);` | $O(1)$ |
        | Retirer en fin | `void removeTailHt(t_ht_list *);` | $O(N)$ |
        | Ajouter en tête | `void addHeadHt(t_ht_list *, int);` | $O(1)$ |
        | Retirer en tête | `void removeHeadHt(t_ht_list *);` | $O(1)$ |

        Retirer en fin est en $O(N)$ : `tail` doit repointer sur l'**avant-dernière**
        cellule, et on ne peut la trouver qu'en parcourant depuis `head` (pas de
        `prev` dans une liste simplement chaînée).

    **2.f)** Écrire `void removeTailHt(t_ht_list *);`.

    ??? success "Correction"
        ```c
        void removeTailHt(t_ht_list *p_list)
        {
            if (p_list->head == NULL)              /* liste vide : rien à faire */
            {
                return;
            }
            if (p_list->head == p_list->tail)      /* une seule cellule */
            {
                free(p_list->head);
                p_list->head = NULL;
                p_list->tail = NULL;
                return;
            }
            p_cell prev = p_list->head;            /* chercher l'avant-dernière */
            while (prev->next != p_list->tail)
            {
                prev = prev->next;
            }
            free(p_list->tail);
            prev->next = NULL;
            p_list->tail = prev;
        }
        ```

        !!! piege "L'erreur du corrigé officiel"
            Il boucle `while (tmp != NULL) { prev = tmp; tmp = tmp->next; }` : à la
            sortie, `prev` est la **dernière** cellule, pas l'avant-dernière, donc
            `prev->next = NULL; tail = prev;` ne retire rien. Il ne libère pas non plus
            la cellule (`free`) et n'a pas de cas « liste vide ». La bonne condition
            d'arrêt est `prev->next != tail` (ou `prev->next->next != NULL`).

    ## Question 3 — Piles et files

    **3.a)** Pourquoi peut-on implémenter une pile ou une file indifféremment avec
    un tableau ou une liste chaînée ?

    ??? success "Correction"
        Pile et file sont définies par leur **comportement** (LIFO / FIFO), pas par
        leur stockage. Avec un tableau (1 indice pour la pile, 2 pour la file) ou une
        liste (simple pour la pile, *head and tail* pour la file), `stack`,
        `unstack`, `enqueue` et `dequeue` se font toutes en $O(1)$ : le choix ne
        change rien au comportement.

    **3.b)** « Les ajouts se font à une extrémité, les retraits à l'autre » : pile ou
    file ? Exemple.

    ??? success "Correction"
        La **file** (FIFO : premier entré, premier sorti). Exemple : la queue à la
        caisse d'un supermarché. On arrive en fin de file, on est servi en tête.

    ### 3.c — La station-service

    Une pompe avec `avail` litres (500 au départ). Une file `fileVehicles` de
    `t_queue` : chaque véhicule est un `int`, les litres qu'il veut :
    40 – 30 – 50 – 32 – 45 – 54 – 18 – 25 – 30 – 42 – 19 – 85 – 10 – 100.
    Fonctions disponibles : `isEmptyQueue()`, `dequeue()`, `enqueue()`.

    **3.c.1)** Écrire `int isEnough(int available, t_queue q_vehicles);` : 1 si le
    carburant suffit pour servir toute la file, 0 sinon.

    ??? success "Correction"
        ```c
        int isEnough(int available, t_queue q_vehicles)
        {
            int demande = 0;
            while (isEmptyQueue(q_vehicles) == 0)
            {
                demande = demande + dequeue(&q_vehicles);
            }
            if (demande <= available)
            {
                return 1;
            }
            return 0;
        }
        ```
        - `<=` et pas `<` : si la demande est **égale** au stock, ça suffit (le
          corrigé officiel met `<`).
        - `dequeue` prend un **pointeur** : `&q_vehicles` (le corrigé écrit
          `dequeue(q_vehicles)`, qui ne compile pas).
        - La file est passée **par valeur** : on vide une copie de la structure.
          Attention, la copie partage les **mêmes cellules** que l'originale : si
          `dequeue` fait `free`, la file de l'appelant est cassée. Dans le doute, on
          peut défiler puis réenfiler chaque valeur.

        Ici : $40+30+50+32+45+54+18+25+30+42+19+85+10+100 = 580 > 500$ → retourne **0**.

    **3.c.2)** Expliquer en détail cette fonction.

    ```c
    void someFunction(int avail, t_queue *p_vehicles)
    {
        while (avail > 0)
        {
            if (isEmptyQueue(*p_vehicles) == 1)
            {
                return;
            }
            int v = dequeue(p_vehicles);
            avail = avail - v;
            if (avail < 0)
            {
                avail = 0;
                enqueue(p_vehicles, v - avail);
            }
        }
        return;
    }
    ```

    ??? success "Correction"
        On sert les véhicules **dans l'ordre de la file** tant qu'il reste du
        carburant. Si la file se vide, tout le monde est servi. Si un véhicule veut
        plus que ce qui reste, on lui donne le reste et il **retourne en fin de file**
        avec ce qui lui manque.

        Déroulé avec 500 L : les 13 premiers véhicules prennent 480 L, il reste 20 L.
        Le dernier veut 100 : `avail` passe à −80, il reçoit 20 L et doit repartir
        en fin de file avec **80 L** manquants. `avail` vaut 0, la boucle s'arrête.

        !!! piege "Le bug caché"
            `avail = 0;` est exécuté **avant** `enqueue(p_vehicles, v - avail);` :
            on réenfile donc `v - 0 = 100`, toute la demande, au lieu des 80 L qui
            manquent. Version juste :
            ```c
            if (avail < 0)
            {
                enqueue(p_vehicles, -avail);    /* ce qui manque : 80 */
                avail = 0;
            }
            ```
            Autre détail : `avail` est passé **par valeur**, donc le stock de
            l'appelant n'est pas mis à jour.

    **3.c.3) Bonus.** Un camion-citerne de 8000 L vient **remplir** la cuve et fait
    la queue. Quelle instruction ?

    ??? success "Correction"
        Une livraison, c'est une demande **négative** : `avail - (-8000)` ajoute
        8000 L.
        ```c
        enqueue(p_vehicles, -8000);     /* ou enqueue(&fileVehicles, -8000); */
        ```

    ### 3.d — Dépilement sécurisé

    Pile implémentée par une liste : `typedef t_std_list t_stack;`. Renvoyer −9999
    pour « pile vide » est ambigu si −9999 est stocké dans la pile.

    **3.d.1)** Pourquoi `int unstack(t_stack *);` prend-elle un **pointeur** ?

    ??? success "Correction"
        Dépiler **modifie** la pile : `head` avance sur la cellule suivante. Sans
        pointeur, on modifierait une copie et la pile de l'appelant ne changerait pas.

    **3.d.1 bis)** Quelle information indique que la pile est vide ?

    ??? success "Correction"
        `head == NULL`.

    **3.d.2)** On passe à `p_cell unstack(t_stack *);`. À quoi sert ce nouveau
    type de retour ?

    ??? success "Correction"
        On récupère l'**adresse de la cellule** dépilée (on accède à sa valeur via
        `->value`). Si on reçoit `NULL`, la pile était vide : plus aucune valeur
        « magique » à réserver.

    **3.d.3)** Écrire cette fonction.

    ??? success "Correction"
        ```c
        p_cell unstack(t_stack *ps)
        {
            if (ps->head == NULL)          /* pile vide */
            {
                return NULL;
            }
            p_cell temp = ps->head;        /* la cellule du sommet */
            ps->head = ps->head->next;     /* le sommet descend */
            temp->next = NULL;             /* on la détache */
            return temp;
        }
        ```
        C'est l'**appelant** qui fera `free()` sur la cellule après avoir lu sa valeur.

    ## Question 4 — Arbres binaires

    ```c
    typedef struct s_node
    {
        int value;
        struct s_node *left, *right;
        int height;
    } *p_node;          /* le sujet a oublié l'étoile : p_node est un pointeur */

    typedef struct s_tree
    {
        p_node root;
    } t_tree;
    ```

    ### 4.a — Arbre parfait

    **4.a.1)** Définition d'un arbre parfait ?

    ??? success "Correction"
        Un arbre dont **tous les niveaux sont complètement remplis** : toutes les
        feuilles sont à la même profondeur.

    **4.a.2)** Conséquence sur le nombre de fils de chaque nœud ?

    ??? success "Correction"
        Chaque nœud a **0 ou 2 fils** : 0 pour les feuilles, 2 pour tous les autres.

    **4.a.3)** Écrire `int isNodeBST(p_node);` : l'arbre dont ce nœud est racine
    est-il un ABR ?

    ??? success "Correction"
        Version du corrigé officiel (comparer chaque nœud à **ses deux fils**) :
        ```c
        int isNodeBST(p_node pn)
        {
            if (pn == NULL)
            {
                return 1;
            }
            if (pn->left != NULL && pn->value < pn->left->value)
            {
                return 0;
            }
            if (pn->right != NULL && pn->value > pn->right->value)
            {
                return 0;
            }
            return isNodeBST(pn->left) && isNodeBST(pn->right);
        }
        ```

        !!! piege "Pourquoi ce n'est pas suffisant"
            Un ABR exige que **tout** le sous-arbre gauche soit plus petit, pas
            seulement le fils gauche. Contre-exemple : racine 10, fils gauche 5, et
            15 à droite de 5. Chaque nœud est bien placé par rapport à ses fils, mais
            15 est à gauche de 10 : ce n'est **pas** un ABR, et la fonction répond 1.

        Version juste : on transmet l'intervalle autorisé.
        ```c
        #include <limits.h>

        int isBSTrange(p_node pn, int min, int max)
        {
            if (pn == NULL)
            {
                return 1;
            }
            if (pn->value < min || pn->value > max)
            {
                return 0;
            }
            return isBSTrange(pn->left, min, pn->value)
                && isBSTrange(pn->right, pn->value, max);
        }

        int isNodeBST(p_node pn)
        {
            return isBSTrange(pn, INT_MIN, INT_MAX);
        }
        ```
        Autre méthode : un parcours **infixe** doit donner des valeurs croissantes.

    **4.a.4)** Écrire `void updateNodeHeight(p_node);` qui met à jour `height` dans
    tout l'arbre (hauteur de `NULL` = −1, d'une feuille = 0).

    ??? success "Correction"
        Parcours **postfixe** : il faut la hauteur des fils **avant** celle du père.
        ```c
        void updateNodeHeight(p_node pn)
        {
            int hl, hr;
            if (pn == NULL)
            {
                return;
            }
            updateNodeHeight(pn->left);
            updateNodeHeight(pn->right);

            if (pn->left == NULL)
                hl = -1;
            else
                hl = pn->left->height;

            if (pn->right == NULL)
                hr = -1;
            else
                hr = pn->right->height;

            if (hl > hr)
                pn->height = 1 + hl;
            else
                pn->height = 1 + hr;
        }
        ```

    ### 4.b — Recherche et parcours

    **4.b.1)** Recherche d'une valeur dans un ABR de $N$ nœuds ou dans un arbre
    quelconque de $N$ nœuds : la différence, en complexité ?

    ??? success "Correction"
        - **Arbre quelconque** : pas d'ordre, il faut potentiellement visiter **toutes**
          les branches → $O(N)$.
        - **ABR** : à chaque nœud, on compare et on ne descend que **d'un seul côté**
          (dichotomie). On parcourt un chemin de la racine vers une feuille :
          $O(h)$. Au pire $O(N)$ si l'ABR est dégénéré, $O(\log_2 N)$ s'il est
          équilibré (cas d'un AVL).

    **4.b.2)** Schéma d'un arbre **non dégénéré** (au moins 2 nœuds à 2 fils) dont le
    parcours **postfixe** donne 5, 3, 1, 2, 6, 4.

    ??? success "Correction"
        Le dernier en postfixe est la **racine** : 4. Une solution (celle du corrigé) :
        ```text
                  4
                /   \
               2     6
              / \
             5   1
                /
               3
        ```
        Postfixe : 5, 3, 1, 2, 6, 4. Les nœuds 4 et 2 ont deux fils.

    **4.b.3)** Parcours de cet arbre :

    ```text
                75
              /    \
            59      83
           /  \       \
         42    62      90
         /            /
       24           87
         \
          37
    ```

    ??? success "Correction"
        | Parcours | Résultat |
        |----------|----------|
        | Infixe | 24 37 42 59 62 75 83 87 90 |
        | Préfixe | 75 59 42 24 37 62 83 90 87 |
        | Postfixe | 37 24 42 62 59 87 90 83 75 |
        | Largeur | 75 59 83 42 62 90 24 87 37 |

    **4.b.4)** Quel parcours renseigne sur la nature de l'arbre ?

    ??? success "Correction"
        L'**infixe** sort les valeurs **triées** par ordre croissant : c'est un **ABR**.

    ### 4.c — Rotations

    ```c
    p_node doSomething(p_node pn)
    {
        p_node temp = pn->left;
        pn->left = temp->right;
        temp->right = pn;
        pn = temp;
        return pn;
    }
    ```

    **4.c.1)** Effet de `mytree.root->left = doSomething(mytree.root->left);` sur :

    ```text
              31
             /  \
           25    50
          /  \
        18    30
       /  \
      6    20
    ```

    ??? success "Correction"
        `doSomething` est une **rotation droite**, appliquée ici au fils gauche de la
        racine (25). Le fils gauche 18 monte, 25 descend à sa droite, et l'ancien
        fils droit de 18 (20) devient le fils gauche de 25.
        ```text
                31
               /  \
             18    50
            /  \
           6    25
               /  \
             20    30
        ```

    **4.c.2)** Que se passe-t-il si on appelle `doSomething(NULL)` ?

    ??? success "Correction"
        **Erreur de segmentation** : la fonction lit `pn->left` sur un pointeur `NULL`.
        Même plantage si `pn->left` vaut `NULL` (on lit alors `temp->right`).

=== "Version papier"

    Sujet du DE du 26 novembre 2022 (N. Flasque) avec le **corrigé officiel** dans
    les cadres de réponse ; la page de garde est retirée. Attention aux erreurs
    signalées dans l'onglet Version simplifiée.

    [![Consignes, Q1, Q2 · DE 2022, p. 3/17](papier/de2022/de2022-p03.jpg){ loading=lazy .papier }](papier/de2022/de2022-p03.jpg)
    <p class="papier-legende">Consignes, Q1, Q2 · DE 2022, p. 3/17</p>

    [![Q2.a à 2.c · DE 2022, p. 4/17](papier/de2022/de2022-p04.jpg){ loading=lazy .papier }](papier/de2022/de2022-p04.jpg)
    <p class="papier-legende">Q2.a à 2.c · DE 2022, p. 4/17</p>

    [![Q2.d, 2.e — complexités · DE 2022, p. 5/17](papier/de2022/de2022-p05.jpg){ loading=lazy .papier }](papier/de2022/de2022-p05.jpg)
    <p class="papier-legende">Q2.d, 2.e — complexités · DE 2022, p. 5/17</p>

    [![Q2.f — removeTailHt() · DE 2022, p. 6/17](papier/de2022/de2022-p06.jpg){ loading=lazy .papier }](papier/de2022/de2022-p06.jpg)
    <p class="papier-legende">Q2.f — removeTailHt() · DE 2022, p. 6/17</p>

    [![Q3.a, 3.b, 3.c — station-service · DE 2022, p. 7/17](papier/de2022/de2022-p07.jpg){ loading=lazy .papier }](papier/de2022/de2022-p07.jpg)
    <p class="papier-legende">Q3.a, 3.b, 3.c — station-service · DE 2022, p. 7/17</p>

    [![Q3.c.1, 3.c.2 · DE 2022, p. 8/17](papier/de2022/de2022-p08.jpg){ loading=lazy .papier }](papier/de2022/de2022-p08.jpg)
    <p class="papier-legende">Q3.c.1, 3.c.2 · DE 2022, p. 8/17</p>

    [![Q3.c.3, 3.d · DE 2022, p. 9/17](papier/de2022/de2022-p09.jpg){ loading=lazy .papier }](papier/de2022/de2022-p09.jpg)
    <p class="papier-legende">Q3.c.3, 3.d · DE 2022, p. 9/17</p>

    [![Q3.d — unstack() · DE 2022, p. 10/17](papier/de2022/de2022-p10.jpg){ loading=lazy .papier }](papier/de2022/de2022-p10.jpg)
    <p class="papier-legende">Q3.d — unstack() · DE 2022, p. 10/17</p>

    [![Q4.a — arbre parfait · DE 2022, p. 11/17](papier/de2022/de2022-p11.jpg){ loading=lazy .papier }](papier/de2022/de2022-p11.jpg)
    <p class="papier-legende">Q4.a — arbre parfait · DE 2022, p. 11/17</p>

    [![Q4.a.3 — isNodeBST() · DE 2022, p. 12/17](papier/de2022/de2022-p12.jpg){ loading=lazy .papier }](papier/de2022/de2022-p12.jpg)
    <p class="papier-legende">Q4.a.3 — isNodeBST() · DE 2022, p. 12/17</p>

    [![Q4.a.4 — updateNodeHeight() · DE 2022, p. 13/17](papier/de2022/de2022-p13.jpg){ loading=lazy .papier }](papier/de2022/de2022-p13.jpg)
    <p class="papier-legende">Q4.a.4 — updateNodeHeight() · DE 2022, p. 13/17</p>

    [![Q4.b.1, 4.b.2 · DE 2022, p. 14/17](papier/de2022/de2022-p14.jpg){ loading=lazy .papier }](papier/de2022/de2022-p14.jpg)
    <p class="papier-legende">Q4.b.1, 4.b.2 · DE 2022, p. 14/17</p>

    [![Q4.b.3 — parcours · DE 2022, p. 15/17](papier/de2022/de2022-p15.jpg){ loading=lazy .papier }](papier/de2022/de2022-p15.jpg)
    <p class="papier-legende">Q4.b.3 — parcours · DE 2022, p. 15/17</p>

    [![Q4.c.1 — rotation · DE 2022, p. 16/17](papier/de2022/de2022-p16.jpg){ loading=lazy .papier }](papier/de2022/de2022-p16.jpg)
    <p class="papier-legende">Q4.c.1 — rotation · DE 2022, p. 16/17</p>

    [![Q4.c.2 · DE 2022, p. 17/17](papier/de2022/de2022-p17.jpg){ loading=lazy .papier }](papier/de2022/de2022-p17.jpg)
    <p class="papier-legende">Q4.c.2 · DE 2022, p. 17/17</p>
