---
title: "Annale — DE du 9 décembre 2023"
---

# Annale — DE du 9 décembre 2023

=== "Version simplifiée"

    1 h 50, sans calculatrice ni documents, réponses directement sur le sujet.
    Noté sur 30 puis ramené à 20 : **2 points** par fonction à écrire, **1 point**
    pour les autres questions. Sujet de N. Flasque. Pas de corrigé officiel : les
    corrections ci-dessous sont les miennes. Le sujet vierge et une copie notée
    (27,2/30, anonymisée) sont dans les deux autres onglets.

    !!! tip "Même squelette que le DE 2022"
        Choix tableau/liste, comptage récursif, liste ht/circulaire, tableau
        pile/file, exercice concret avec une file, `dequeue` sécurisé, arbre
        dégénéré/parfait, parcours, rotation. Fais les deux à la suite.

    ## Question 1 — Tableau ou liste chaînée ?

    **Q1.** On veut stocker des valeurs **triées**. Tableau ou liste chaînée ? Critères.

    ??? success "Correction"
        **Liste chaînée.** Insérer une valeur à sa place dans un tableau oblige à
        **décaler** toutes les suivantes ($O(N)$ déplacements) ; dans une liste, une
        fois la place trouvée, on raccroche deux pointeurs ($O(1)$). Pareil pour la
        suppression. Et le nombre de valeurs n'a pas besoin d'être connu à l'avance.

        Critères à citer : nombre de valeurs connu à l'avance (→ tableau), accès
        fréquent à n'importe quel élément (→ tableau), insertions et suppressions
        fréquentes (→ liste).

    ## Question 2 — Arbres et listes circulaires

    ```c
    typedef struct s_tree
    {
        t_node *root;
    } t_tree;

    t_tree mytree;
    ```

    **2.a)** Que contient le champ `root` de `mytree` ?

    ??? success "Correction"
        L'**adresse du nœud racine** de l'arbre (`NULL` si l'arbre est vide).

    **2.b)** Comment compter les éléments d'un arbre ?

    ??? success "Correction"
        Par **récursivité** depuis la racine : un nœud `NULL` compte 0, sinon
        1 + le nombre de nœuds du sous-arbre gauche + celui du sous-arbre droit.
        ```c
        int countNodes(t_node *pn)
        {
            if (pn == NULL)
            {
                return 0;
            }
            return 1 + countNodes(pn->left) + countNodes(pn->right);
        }

        int countElements(t_tree t)
        {
            return countNodes(t.root);
        }
        ```

    **2.c)** Avantages et inconvénients d'un `countElements()` récursif plutôt
    qu'itératif ?

    ??? success "Correction"
        - **Avantage** : un arbre est une structure récursive, le code est court et
          suit la définition. En itératif, il faut gérer soi-même une **pile** (ou une
          file) de nœuds à visiter.
        - **Inconvénient** : un appel de fonction par nœud, donc plus de **mémoire**
          (pile d'appels) et un peu plus de **temps**. Sur un arbre dégénéré très
          profond, risque de dépassement de pile.

        !!! piege "Pas « plus de complexité »"
            Les deux versions sont en $O(N)$ : chaque nœud est visité une fois. Ce
            qui coûte plus en récursif, ce sont les appels, pas la complexité.

    ```c
    struct s_ht_list
    {
        p_cell head;
        p_cell tail;
    };
    typedef struct s_ht_list t_ht_list;
    typedef t_ht_list t_circ_list;
    ```

    **2.d)** Schéma de la `t_circ_list` `myCircList` qui contient 16, −5, 32 et 17.

    ??? success "Correction"
        ```text
           myCircList
         ┌──────┬──────┐
         │ head │ tail │
         └──┬───┴──┬───┘
            │      └──────────────────────────────────────┐
            ▼                                             ▼
          [ 16 | @ ]──▶ [ -5 | @ ]──▶ [ 32 | @ ]──▶ [ 17 | @ ]
            ▲                                             │
            └─────────────────────────────────────────────┘
        ```
        Aucun `NULL` : le `next` de la dernière cellule pointe sur la **première**.

    **2.e)** Pourquoi implémenter la liste circulaire avec une `t_ht_list` plutôt
    qu'une `t_std_list` ?

    ??? success "Correction"
        Dans une liste circulaire, ajouter **en tête** oblige aussi à modifier
        `tail->next` (la dernière cellule doit pointer sur la nouvelle tête). Avec
        `tail`, on l'a directement : ajout en tête et en fin en $O(1)$. Avec une liste
        simple, il faudrait faire **tout le tour** pour retrouver la dernière
        cellule : $O(N)$.

    **2.f)** Écrire `void addHeadCirc(t_circ_list *p_list, int value);`
    (`createCell()` disponible).

    ??? success "Correction"
        ```c
        void addHeadCirc(t_circ_list *p_list, int value)
        {
            t_cell *newcell = createCell(value);
            if (p_list->head == NULL)              /* liste vide */
            {
                newcell->next = newcell;           /* elle pointe sur elle-même */
                p_list->head = newcell;
                p_list->tail = newcell;
            }
            else
            {
                newcell->next = p_list->head;
                p_list->head = newcell;
                p_list->tail->next = newcell;      /* on referme la boucle */
            }
        }
        ```
        Les deux oublis classiques : le `newcell->next = newcell` du cas vide, et le
        `tail->next = newcell` qui referme le cercle.

    ## Question 3 — Piles et files

    **3.a)** Compléter le tableau.

    ??? success "Correction"
        | Implémentation | Pile ou file ? | Justification |
        |----------------|:--------------:|---------------|
        | Liste chaînée simple | **Pile** | On ajoute et retire en **tête** : $O(1)$ |
        | Liste *head and tail* | **File** | On enfile en fin (`tail`) et on défile en tête (`head`) : $O(1)$ |
        | Tableau avec deux indices | **File** | Un indice pour défiler (`first`), un pour enfiler (`last`), en tableau circulaire |
        | Tableau avec un indice | **Pile** | Un seul indice suffit : le **sommet** (nombre d'éléments) |

    **3.b)** « Les ajouts et les suppressions se font à une **seule** extrémité » :
    pile ou file ? Exemple.

    ??? success "Correction"
        La **pile** (LIFO : dernier entré, premier sorti). Exemple : une pile
        d'assiettes, on pose et on reprend toujours celle du dessus.

    ### 3.c — L'usine de colis

    Chaque colis est un `float` (son poids). Règle : un colis de **plus de 10 kg**
    est coupé en 2 colis égaux qui repartent **en fin de file** ; sinon il va dans le
    camion. Le tapis `tapisr` est une `t_queue`, le camion `camion` une `t_stack`.
    File de départ : 22 – 7.5 – 16 – 7 – 34 – 54 – 12 – 2.5 – 14 – 4.2 – 19 – 20 – 10 – 100.
    Fonctions disponibles : `isEmptyQueue()`, `dequeue()`, `enqueue()`, `stack()`.

    **3.c.1)** Écrire `void processPackages(t_queue *, t_stack *);` qui traite tous
    les colis.

    ??? success "Correction"
        ```c
        void processPackages(t_queue *p_tapis, t_stack *p_camion)
        {
            while (isEmptyQueue(*p_tapis) == 0)
            {
                float poids = dequeue(p_tapis);
                if (poids > 10.0)
                {
                    enqueue(p_tapis, poids / 2);
                    enqueue(p_tapis, poids / 2);
                }
                else
                {
                    stack(p_camion, poids);
                }
            }
        }
        ```
        - `isEmptyQueue` prend la file **par valeur** : `*p_tapis`, pas `p_tapis`.
        - `> 10.0` strictement : un colis de 10 kg part tel quel.
        - La boucle se termine : chaque découpe divise le poids par 2, on finit
          toujours sous 10 kg.

    **3.c.2)** Expliquer en détail cette fonction.

    ```c
    int someFunction(t_queue tapis)
    {
        int res = 0;
        while (isEmptyQueue(tapis) == 0)
        {
            int res2 = 1;
            float val = dequeue(&tapis);
            while (val > 10.0)
            {
                res2 *= 2;
                val /= 2;
            }
            res += res2;
        }
        return res;
    }
    ```

    ??? success "Correction"
        Elle calcule **combien de colis finiront dans le camion**, sans faire le
        traitement. Pour chaque colis, `res2` double à chaque découpe jusqu'à passer
        sous 10 kg : un colis coupé $k$ fois donne $2^k$ petits colis. `res` fait la
        somme.

        | Colis | 22 | 7.5 | 16 | 7 | 34 | 54 | 12 | 2.5 | 14 | 4.2 | 19 | 20 | 10 | 100 |
        |-------|----|-----|----|---|----|----|----|-----|----|-----|----|----|----|-----|
        | Découpes | 2 | 0 | 1 | 0 | 2 | 3 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 4 |
        | `res2` | 4 | 1 | 2 | 1 | 4 | 8 | 2 | 1 | 2 | 1 | 2 | 2 | 1 | 16 |

        Résultat : **47** colis. (20 → 10 : une seule découpe, car 10 n'est pas $> 10$.)

        La file est passée **par valeur** : l'appelant garde sa variable `tapis`.
        Attention quand même, si la file est une liste, la copie partage les mêmes
        cellules et un `dequeue` qui fait `free` abîmerait l'originale.

    **3.c.3) Bonus.** Pourquoi une **pile** pour le camion plutôt qu'une file ?

    ??? success "Correction"
        Un camion se charge et se décharge **par une seule porte** : le dernier colis
        chargé est près de la porte, c'est le premier qu'on sortira (LIFO). C'est
        exactement une pile.

    ### 3.d — Défilement sécurisé

    File implémentée par une liste : `typedef t_ht_list t_queue;`. Renvoyer −9999
    pour « file vide » est ambigu si −9999 est stocké dans la file.

    **3.d.1)** Pourquoi `dequeue()` prend-elle un **pointeur** ?

    ??? success "Correction"
        Défiler **modifie** la file : `head` avance, et `tail` passe à `NULL` quand
        on retire la dernière cellule. Sans pointeur, on modifierait une copie.

    **3.d.1 bis)** Quelle information indique que la file est vide ?

    ??? success "Correction"
        `head == NULL` (et alors `tail == NULL` aussi).

    **3.d.2)** On passe à `t_cell *dequeue(t_queue *);` (le sujet écrit
    `t*_cell dequeue(t_stack *)`, c'est une coquille). Utilité de ce type de
    retour ?

    ??? success "Correction"
        On renvoie l'**adresse de la cellule** défilée : on lit sa valeur avec
        `->value`. Si on reçoit `NULL`, la file était vide. Plus de valeur
        « magique » réservée.

    **3.d.3)** Écrire cette fonction.

    ??? success "Correction"
        ```c
        t_cell *dequeue(t_queue *pq)
        {
            if (pq->head == NULL)              /* file vide */
            {
                return NULL;
            }
            t_cell *res = pq->head;            /* la cellule de tête */
            pq->head = pq->head->next;
            if (pq->head == NULL)              /* c'était la dernière */
            {
                pq->tail = NULL;
            }
            res->next = NULL;                  /* on la détache */
            return res;
        }
        ```
        Le piège : oublier de remettre `tail` à `NULL` quand la file devient vide.
        `tail` pointerait alors sur une cellule qui n'est plus dans la file.

    ## Question 4 — Arbres binaires

    ```c
    typedef struct s_node
    {
        int value;
        struct s_node *left, *right;
        int height;
    } t_node;

    typedef struct s_tree
    {
        t_node *root;      /* le sujet écrit p_node, c'est-à-dire t_node * */
    } t_tree;
    ```

    ### 4.a — Arbre dégénéré

    **4.a.1)** Définition d'un arbre dégénéré ?

    ??? success "Correction"
        Un arbre où **chaque nœud a au plus un fils** : il a la forme d'une liste
        chaînée (hauteur $N - 1$ pour $N$ nœuds).

    **4.a.2)** Conséquence sur le nombre de fils ?

    ??? success "Correction"
        Chaque nœud a **0 ou 1 fils**, jamais 2.

    **4.a.3)** Écrire `int isDegenNode(t_node *);` : l'arbre dont ce nœud est
    racine est-il dégénéré ?

    ??? success "Correction"
        ```c
        int isDegenNode(t_node *pn)
        {
            if (pn == NULL)
            {
                return 1;
            }
            if (pn->left != NULL && pn->right != NULL)    /* deux fils : perdu */
            {
                return 0;
            }
            if (pn->left != NULL)
            {
                return isDegenNode(pn->left);
            }
            return isDegenNode(pn->right);    /* le fils droit, ou NULL */
        }
        ```
        On ne descend que dans **le** fils qui existe : complexité $O(N)$, et la
        récursion s'arrête au premier nœud à deux fils.

    **4.a.4)** Écrire `int maxNodeHeight(t_node *);` : le maximum de `height` parmi
    tous les nœuds de l'arbre (les hauteurs sont déjà à jour).

    ??? success "Correction"
        Version générale, par parcours :
        ```c
        int maxNodeHeight(t_node *pn)
        {
            if (pn == NULL)
            {
                return -1;
            }
            int m = pn->height;
            int ml = maxNodeHeight(pn->left);
            int mr = maxNodeHeight(pn->right);
            if (ml > m)
                m = ml;
            if (mr > m)
                m = mr;
            return m;
        }
        ```

        !!! tip "Le piège de la question"
            Si les hauteurs sont à jour, la racine a **forcément** la plus grande
            (hauteur du père = 1 + max de celles des fils). La réponse attendue peut
            donc être simplement `return (pn == NULL) ? -1 : pn->height;`. Le dire
            montre qu'on a compris.

    ### 4.b — Recherche et parcours

    **4.b.1)** Recherche dans un **AVL** de $N$ nœuds ou dans un **ABR quelconque**
    de $N$ nœuds : la différence, en complexité ?

    ??? success "Correction"
        Dans les deux, on descend d'un seul côté à chaque nœud : coût = hauteur $h$.
        - **ABR quelconque** : $h$ peut valoir $N - 1$ s'il est dégénéré → $O(N)$ au pire.
        - **AVL** : toujours équilibré ($|BF| \le 1$), donc $h$ reste en
          $O(\log_2 N)$ → recherche en $O(\log_2 N)$ **garantie**.

    **4.b.2)** Schéma d'un arbre **non dégénéré** (au moins 2 nœuds à 2 fils) dont le
    parcours **préfixe** donne 3, 4, 1, 6, 5, 2.

    ??? success "Correction"
        Le premier en préfixe est la **racine** : 3. Une solution :
        ```text
                 3
               /   \
              4     5
             / \   /
            1   6 2
        ```
        Préfixe : 3, 4, 1, 6, 5, 2. Les nœuds 3 et 4 ont deux fils.

    **4.b.3)** Parcours de cet arbre :

    ```text
                       20
                   /        \
                 7            53
               /   \        /    \
              4     15     46     80
             /     /  \   /      /  \
            2     11  18 29     69   86
                          \       \
                           37      74
                                     \
                                      75
    ```

    ??? success "Correction"
        | Parcours | Résultat |
        |----------|----------|
        | Infixe | 2 4 7 11 15 18 20 29 37 46 53 69 74 75 80 86 |
        | Préfixe | 20 7 4 2 15 11 18 53 46 29 37 80 69 74 75 86 |
        | Postfixe | 2 4 11 18 15 7 37 29 46 75 74 69 86 80 53 20 |
        | Largeur | 20 7 53 4 15 46 80 2 11 18 29 69 86 37 74 75 |

    **4.b.4)** Quel parcours renseigne sur la nature de l'arbre ?

    ??? success "Correction"
        L'**infixe** sort les valeurs **triées** par ordre croissant : c'est un **ABR**.

    ### 4.c — Rotations

    ```c
    t_node *doSomething(t_node *pn)
    {
        t_node *temp = pn->right;
        pn->right = temp->left;
        temp->left = pn;
        pn = temp;
        return pn;
    }
    ```

    **4.c.1)** Effet de `mytree.root->right = doSomething(mytree.root->right);` sur :

    ```text
              18
            /    \
           4      59
            \    /  \
            15  42   62
           /   /
          14  24
                \
                 37
    ```

    ??? success "Correction"
        `doSomething` est une **rotation gauche** (l'inverse de 2022), appliquée au
        fils droit de la racine (59). `temp` = 62 monte, 59 devient son fils
        **gauche**, et l'ancien fils gauche de 62 (`NULL`) devient le fils droit de 59.
        ```text
              18
            /    \
           4      62
            \    /
            15  59
           /   /
          14  42
             /
            24
              \
               37
        ```
        La racine 18 et tout le sous-arbre gauche ne bougent pas.

        !!! piege "Le réflexe"
            Lis **quel fils** monte : `pn->right` → rotation gauche, `pn->left` →
            rotation droite. Ensuite, suis les trois affectations une par une sur ton
            schéma.

    **4.c.2)** Que se passe-t-il si on appelle `doSomething(NULL)` ?

    ??? success "Correction"
        **Erreur de segmentation** : la fonction lit `pn->right` sur un pointeur
        `NULL`. Même plantage si `pn->right` vaut `NULL` (on lit alors `temp->left`).

=== "Version papier"

    Sujet vierge du DE du 9 décembre 2023 (N. Flasque), page de garde retirée.

    [![Consignes, Q1, Q2 · DE 2023, p. 3/16](papier/de2023/de2023-p03.jpg){ loading=lazy .papier }](papier/de2023/de2023-p03.jpg)
    <p class="papier-legende">Consignes, Q1, Q2 · DE 2023, p. 3/16</p>

    [![Q2.a à 2.c · DE 2023, p. 4/16](papier/de2023/de2023-p04.jpg){ loading=lazy .papier }](papier/de2023/de2023-p04.jpg)
    <p class="papier-legende">Q2.a à 2.c · DE 2023, p. 4/16</p>

    [![Q2.d à 2.f — liste circulaire · DE 2023, p. 5/16](papier/de2023/de2023-p05.jpg){ loading=lazy .papier }](papier/de2023/de2023-p05.jpg)
    <p class="papier-legende">Q2.d à 2.f — liste circulaire · DE 2023, p. 5/16</p>

    [![Q3.a, 3.b, 3.c — usine de colis · DE 2023, p. 6/16](papier/de2023/de2023-p06.jpg){ loading=lazy .papier }](papier/de2023/de2023-p06.jpg)
    <p class="papier-legende">Q3.a, 3.b, 3.c — usine de colis · DE 2023, p. 6/16</p>

    [![Q3.c.1 — processPackages() · DE 2023, p. 7/16](papier/de2023/de2023-p07.jpg){ loading=lazy .papier }](papier/de2023/de2023-p07.jpg)
    <p class="papier-legende">Q3.c.1 — processPackages() · DE 2023, p. 7/16</p>

    [![Q3.c.2, 3.c.3 · DE 2023, p. 8/16](papier/de2023/de2023-p08.jpg){ loading=lazy .papier }](papier/de2023/de2023-p08.jpg)
    <p class="papier-legende">Q3.c.2, 3.c.3 · DE 2023, p. 8/16</p>

    [![Q3.d — dequeue sécurisé · DE 2023, p. 9/16](papier/de2023/de2023-p09.jpg){ loading=lazy .papier }](papier/de2023/de2023-p09.jpg)
    <p class="papier-legende">Q3.d — dequeue sécurisé · DE 2023, p. 9/16</p>

    [![Q3.d.3 · DE 2023, p. 10/16](papier/de2023/de2023-p10.jpg){ loading=lazy .papier }](papier/de2023/de2023-p10.jpg)
    <p class="papier-legende">Q3.d.3 · DE 2023, p. 10/16</p>

    [![Q4.a — arbre dégénéré · DE 2023, p. 11/16](papier/de2023/de2023-p11.jpg){ loading=lazy .papier }](papier/de2023/de2023-p11.jpg)
    <p class="papier-legende">Q4.a — arbre dégénéré · DE 2023, p. 11/16</p>

    [![Q4.a.4 — maxNodeHeight() · DE 2023, p. 12/16](papier/de2023/de2023-p12.jpg){ loading=lazy .papier }](papier/de2023/de2023-p12.jpg)
    <p class="papier-legende">Q4.a.4 — maxNodeHeight() · DE 2023, p. 12/16</p>

    [![Q4.b.1, 4.b.2 · DE 2023, p. 13/16](papier/de2023/de2023-p13.jpg){ loading=lazy .papier }](papier/de2023/de2023-p13.jpg)
    <p class="papier-legende">Q4.b.1, 4.b.2 · DE 2023, p. 13/16</p>

    [![Q4.b.3, 4.b.4, 4.c.1 · DE 2023, p. 14/16](papier/de2023/de2023-p14.jpg){ loading=lazy .papier }](papier/de2023/de2023-p14.jpg)
    <p class="papier-legende">Q4.b.3, 4.b.4, 4.c.1 · DE 2023, p. 14/16</p>

    [![Q4.c.1 — rotation · DE 2023, p. 15/16](papier/de2023/de2023-p15.jpg){ loading=lazy .papier }](papier/de2023/de2023-p15.jpg)
    <p class="papier-legende">Q4.c.1 — rotation · DE 2023, p. 15/16</p>

    [![Q4.c.2 · DE 2023, p. 16/16](papier/de2023/de2023-p16.jpg){ loading=lazy .papier }](papier/de2023/de2023-p16.jpg)
    <p class="papier-legende">Q4.c.2 · DE 2023, p. 16/16</p>

=== "Copie corrigée"

    Copie d'étudiant notée **27,2/30** (18,1/20) par le correcteur, avec ses
    annotations en rouge. Le nom est masqué et la page de garde retirée. Les
    réponses sont celles de l'étudiant : **pas toutes justes** (4.a.4, 4.c.1, le
    bonus 3.c.3), compare avec l'onglet Version simplifiée.

    [![Consignes, Q1, Q2 · DE 2023, copie corrigée, p. 3/16](papier/de2023-copie/copie2023-p03.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p03.jpg)
    <p class="papier-legende">Consignes, Q1, Q2 · DE 2023, copie corrigée, p. 3/16</p>

    [![Q2.a à 2.c · DE 2023, copie corrigée, p. 4/16](papier/de2023-copie/copie2023-p04.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p04.jpg)
    <p class="papier-legende">Q2.a à 2.c · DE 2023, copie corrigée, p. 4/16</p>

    [![Q2.d à 2.f — liste circulaire · DE 2023, copie corrigée, p. 5/16](papier/de2023-copie/copie2023-p05.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p05.jpg)
    <p class="papier-legende">Q2.d à 2.f — liste circulaire · DE 2023, copie corrigée, p. 5/16</p>

    [![Q3.a, 3.b, 3.c — usine de colis · DE 2023, copie corrigée, p. 6/16](papier/de2023-copie/copie2023-p06.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p06.jpg)
    <p class="papier-legende">Q3.a, 3.b, 3.c — usine de colis · DE 2023, copie corrigée, p. 6/16</p>

    [![Q3.c.1 — processPackages() · DE 2023, copie corrigée, p. 7/16](papier/de2023-copie/copie2023-p07.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p07.jpg)
    <p class="papier-legende">Q3.c.1 — processPackages() · DE 2023, copie corrigée, p. 7/16</p>

    [![Q3.c.2, 3.c.3 · DE 2023, copie corrigée, p. 8/16](papier/de2023-copie/copie2023-p08.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p08.jpg)
    <p class="papier-legende">Q3.c.2, 3.c.3 · DE 2023, copie corrigée, p. 8/16</p>

    [![Q3.d — dequeue sécurisé · DE 2023, copie corrigée, p. 9/16](papier/de2023-copie/copie2023-p09.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p09.jpg)
    <p class="papier-legende">Q3.d — dequeue sécurisé · DE 2023, copie corrigée, p. 9/16</p>

    [![Q3.d.3 · DE 2023, copie corrigée, p. 10/16](papier/de2023-copie/copie2023-p10.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p10.jpg)
    <p class="papier-legende">Q3.d.3 · DE 2023, copie corrigée, p. 10/16</p>

    [![Q4.a — arbre dégénéré · DE 2023, copie corrigée, p. 11/16](papier/de2023-copie/copie2023-p11.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p11.jpg)
    <p class="papier-legende">Q4.a — arbre dégénéré · DE 2023, copie corrigée, p. 11/16</p>

    [![Q4.a.4 — maxNodeHeight() · DE 2023, copie corrigée, p. 12/16](papier/de2023-copie/copie2023-p12.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p12.jpg)
    <p class="papier-legende">Q4.a.4 — maxNodeHeight() · DE 2023, copie corrigée, p. 12/16</p>

    [![Q4.b.1, 4.b.2 · DE 2023, copie corrigée, p. 13/16](papier/de2023-copie/copie2023-p13.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p13.jpg)
    <p class="papier-legende">Q4.b.1, 4.b.2 · DE 2023, copie corrigée, p. 13/16</p>

    [![Q4.b.3, 4.b.4, 4.c.1 · DE 2023, copie corrigée, p. 14/16](papier/de2023-copie/copie2023-p14.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p14.jpg)
    <p class="papier-legende">Q4.b.3, 4.b.4, 4.c.1 · DE 2023, copie corrigée, p. 14/16</p>

    [![Q4.c.1 — rotation · DE 2023, copie corrigée, p. 15/16](papier/de2023-copie/copie2023-p15.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p15.jpg)
    <p class="papier-legende">Q4.c.1 — rotation · DE 2023, copie corrigée, p. 15/16</p>

    [![Q4.c.2 · DE 2023, copie corrigée, p. 16/16](papier/de2023-copie/copie2023-p16.jpg){ loading=lazy .papier }](papier/de2023-copie/copie2023-p16.jpg)
    <p class="papier-legende">Q4.c.2 · DE 2023, copie corrigée, p. 16/16</p>
