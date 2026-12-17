---
title: "Fiche DE — Les 4 chapitres en relecture rapide"
description: "Fiche de relecture pour le DE de probabilités : les notions des 4 chapitres expliquées simplement, le rôle de chaque formule, les pièges et la méthode des exercices du DE 2025-2026."
---

# Fiche DE — Relecture rapide des 4 chapitres

!!! info "Le DE : jeudi 17 décembre 2026, 13h50-15h40 (1h50)"
    - **Programme** : les 4 chapitres (espace probabilisé, conditionnement, variables discrètes, variables continues).
    - **Calculatrice autorisée**, documents interdits.
    - **Donné dans le sujet** (pas à apprendre, juste à savoir utiliser) :
      les **variances** des lois uniformes, binomiale, binomiale négative, Poisson, exponentielle,
      la **densité de la loi normale** et la **table de $\Phi$**. Elles sont marquées :material-gift-outline: dans cette fiche.
    - **Tout le reste est à connaître**, en particulier les **espérances** et les $P(X = k)$ des lois usuelles.

!!! methode "Le jour J, pour chaque exercice"
    1. **Lire l'énoncé en entier.**
    2. **Poser les évènements et les variables** par écrit : « Soit $A$ l'évènement… », « Soit $X$ le nombre de… ».
    3. **Identifier la loi** et la justifier en une phrase.
    4. **Formule littérale d'abord**, application numérique à la fin.
    5. **Justifier chaque étape** (« car indépendants », « car $P(B) > 0$ »…) : une réponse sans justification est ignorée.
    6. **Vérifier le bon sens** : une probabilité est entre 0 et 1, une variance est $\ge 0$.

Les formulaires complets sont dans le [formulaire](formulaire.md). Ici, on explique **pourquoi** et **quand** on utilise chaque chose.

---

## Mes points faibles (à relire en premier)

D'après les erreurs faites pendant les révisions : **la plupart viennent du début de l'exercice** (poser $X$, lire « avant / après », reconnaître la loi), **pas des calculs**. Prendre 2 minutes par exercice pour bien poser les choses.

### 1. Poser les variables : « $X$ compte quoi ? »

!!! piege "Erreurs faites"
    - Disques durs : « $X$ = nombre de disques, $Y$ = nombre d'années ». **Faux** : les variables étaient les **durées de vie** $D_1$ et $D_2$. « 1 an » n'est pas une variable, c'est un **seuil**.
    - Péage : loi du **numéro de guichet** (uniforme sur $\{1, \dots, n\}$). **Faux** : $X_k$ = le **nombre de voitures** au guichet $k$, qui va de 0 à $N$.
    - Dé, $X = 1$ si pair : hésitation entre $\{1, \dots, 6\}$ ($\Omega$, ce qui se passe) et $\{0, 1\}$ ($X(\Omega)$, les valeurs de $X$).

!!! methode "Réflexe avant tout calcul"
    1. Écrire en toutes lettres : « $X$ = **le nombre de** … » ou « $X$ = **la durée de** … ».
    2. Écrire : « $X$ prend les valeurs … ».
    3. Repérer les **nombres fixés** de l'énoncé (seuils, $n$, $r$) : ce ne sont **pas** des variables.

### 2. Gauche ou droite ?

!!! piege "Erreurs faites"
    - Notes $\mathcal N(10, 4)$, « **moins** de 14 » → écrit $1 - \Phi(1)$. **Faux** : à gauche, c'est $\Phi(1) = 0{,}841$. (Vérif : 14 est au-dessus de la moyenne, donc **plus** de 50 %.)
    - Disques durs : formule du jeu vidéo recopiée ($1 - e^{-\dots}$, à gauche), alors que « **survivre** plus d'1 an » est **à droite** ($e^{-\lambda}$).
    - Confusion entre le « $1 -$ » de $F(x) = 1 - e^{-\lambda x}$ (il fait partie de la formule de gauche) et le « $1 -$ » de « à droite ».

!!! methode "Réflexe pour chaque évènement"
    | Je lis… | Côté | Exponentielle | Normale |
    |---|---|---|---|
    | « moins de », « avant », « inférieur » | **gauche** | $1 - e^{-\lambda x}$ | $\Phi(z)$ |
    | « plus de », « après », « survivre », « dépasser » | **droite** | $e^{-\lambda x}$ | $1 - \Phi(z)$ |

    Écrire « avant ou après $x$ ? → gauche ou droite ? » sur le brouillon, **puis** la formule. Et **ne jamais recopier** la formule de l'exercice précédent.

### 3. Reconnaître la loi et ses deux paramètres

!!! piege "Erreurs faites"
    - Images saccadées : « on n'a pas le nombre d'essais ni de succès ». Si : **les essais = les $g$ images**, **le succès = « saccadée »**, proba $p$. Donc $\mathcal B(g, p)$.
    - « Binomiale $n = 20$ » sans le $p$ → il fallait $\mathcal B(20, \frac14)$.
    - Lancer jusqu'à **deux** 6 → écrit $\mathcal{BN}(6, \dots)$. Il fallait $\mathcal{BN}(2, \frac16)$ : $r$ = **nombre de succès voulus**, le 6 est la face qui compte comme succès.
    - Redémarrage → écrit $\mathcal{BN}(r, f)$. $f$ (images par seconde) n'est **pas une proba** ; il fallait $\mathcal{BN}(3, r)$.

!!! methode "Les 4 questions à se poser"
    1. **Qui sont les essais ?** (les images, les conducteurs, les lancers…) **Combien ?**
    2. **Qu'est-ce que je compte ?** C'est le « succès », même si c'est une mauvaise chose (panne, bug).
    3. **Quelle est la proba d'un succès ?**
    4. Le nombre d'essais est **fixé** → binomiale. Le nombre de **succès** est fixé → binomiale négative. Pas d'essais, juste un nombre d'évènements sur une durée → Poisson.

    Puis écrire la loi avec **ses deux paramètres** : un **nombre** ($n$ ou $r$) et une **proba** $p$.

### 4. Ne jamais supposer l'indépendance

!!! piege "Erreur faite"
    $E(X_A X_B) = P(A)\,P(B)$. **Faux** : c'est $P(A \cap B)$. Le produit n'est permis **que si l'énoncé dit « indépendants »**, et il faut l'écrire : « d'après l'énoncé, … indépendants, donc … ».

### 5. Erreurs de calcul et de lecture

| Erreur faite | Ce qu'il fallait |
|---|---|
| Uniforme sur $[2, 6]$ : $f(x) = \frac x4$ | $f(x) = \frac14$, une **constante** (c'est $F(x) = \frac{x - 2}{4}$ qui dépend de $x$) |
| $P(X > 4) = e^{-x/2}$, laissé avec $x$ | **remplacer $x$ par le seuil** : $e^{-4/2} = e^{-2} \approx 0{,}135$ |
| $\int_{-\infty}^1 \frac x2\,dx$ avec $f = \frac x2$ sur $[0, 2]$ | **intégrer seulement là où $f \ne 0$** : $\int_0^1 \frac x2\,dx = \frac14$ |
| $P(S = 1) = g\,(1-p)^{g-1}$ | ne pas perdre le $p$ : $g\,\mathbf{p}\,(1-p)^{g-1}$ |
| $E(N) = 1 \times P(A_1) + 2 \times P(A_2) + \dots$ | le $k$ de $\sum k\,P(N = k)$, ce sont les **valeurs** de $N$, pas les numéros des évènements. Avec des indicatrices : $E(N) = P(A_1) + P(A_2) + P(A_3)$ |
| Système $\mu, \sigma$ avec une seule équation | utiliser **les deux** équations, puis les **soustraire** |
| $\Phi(-1)$ : « on remet en positif » | c'est la **symétrie** : $\Phi(-1) = 1 - \Phi(1)$ |

### 6. Habitudes de copie

- **Aller jusqu'au nombre final** : E, V, Cov… ne pas s'arrêter à la formule (c'est noté, et ça resert à la question suivante).
- **Répondre à toutes les sous-questions** : oublis de $F(0)$, de la conclusion « indépendantes ou non », d'une 3ᵉ question. À la fin de chaque exercice, **relire l'énoncé et cocher chaque question**.
- **Rédaction précise** :
    - « $E(X) = \frac1\lambda = 2$, donc $\lambda = \frac12$ » (et pas « $\lambda = 2$ donc $\lambda = \frac12$ ») ;
    - « $P(D_1 > 1)$ » (une **durée** est > 1) et pas « $P(A > 1)$ » ($A$ est un évènement) ;
    - parenthèses : $\frac{(180 - \mu)}{\sigma}$, pas $180 - \mu/\sigma$.

### Ce qui est acquis ✅

La méthode « contraire → indépendance → produit », les primitives et les intégrales (trouver $c$, $F(x)$, $P(X < Y)$), les tableaux à double entrée (marges, « case ÷ marge », $E(XY)$, covariance), la démonstration avec les indicatrices, le centrage-réduction, $V(aX + b) = a^2V(X)$ et le transfert.

---

## Chapitre 1 — Espace probabilisé

**L'idée** : on décrit une expérience aléatoire avec trois choses.

| Objet | C'est quoi | Exemple (un dé) |
|---|---|---|
| $\Omega$, l'univers | tous les résultats possibles | $\{1, \dots, 6\}$ |
| Un évènement | un « paquet » de résultats | « pair » $= \{2, 4, 6\}$ |
| $P$ | un nombre entre 0 et 1 pour chaque évènement, avec $P(\Omega) = 1$ | $P(\text{pair}) = 1/2$ |

**Traduire les mots en ensembles** (c'est la base de tout) :

| Français | Maths |
|---|---|
| $A$ **et** $B$ | $A \cap B$ |
| $A$ **ou** $B$ (au moins un) | $A \cup B$ |
| **non** $A$ | $\overline{A}$ |
| $A$ et $B$ ne peuvent pas arriver ensemble (**incompatibles**) | $A \cap B = \emptyset$ |

**Les formules et à quoi elles servent :**

- **De Morgan** : $\overline{A \cup B} = \overline{A} \cap \overline{B}$ et $\overline{A \cap B} = \overline{A} \cup \overline{B}$.
  Sert à transformer « non (au moins un) » en « aucun ».
- **Contraire** : $P(\overline{A}) = 1 - P(A)$.
- **Réunion** : $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. On retire l'intersection parce qu'elle est comptée deux fois.
- **Poincaré (3 évènements)** : on ajoute les 3 seuls, on retire les 3 intersections de 2, on rajoute l'intersection des 3.
- **Équiprobabilité** : $P(A) = \dfrac{\text{nb de cas favorables}}{\text{nb de cas possibles}}$.

!!! methode "Réflexe n°1 : « au moins un » → passer par le contraire"
    $$P(\text{au moins un}) = 1 - P(\text{aucun})$$
    Exemple : 2 lancers de dé, $P(\text{au moins un } 6) = 1 - \left(\tfrac56\right)^2 = \tfrac{11}{36}$.

!!! piege "Erreurs vues en révision"
    - $\frac16 \times \frac16$, c'est « **deux** 6 », pas « au moins un 6 ».
    - $\frac16 + \frac16$ compte le cas $(6,6)$ deux fois : il faut retirer $\frac{1}{36}$.

**Système complet d'évènements (SCE)** : des évènements qui ne se chevauchent pas et qui couvrent tout $\Omega$. Le plus simple : $\{A, \overline{A}\}$. Sert pour les probabilités totales.

---

## Chapitre 2 — Probabilités conditionnelles

**L'idée** : on **sait** que $B$ est arrivé. L'univers se réduit à $B$, et on recalcule les probas à l'intérieur de $B$.

$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \qquad (P(B) > 0)$$

Se lit « proba de $A$ **sachant** $B$ ». Ce qui est **après** la barre, c'est ce qu'on sait : il va au **dénominateur**.

| Formule | Quand l'utiliser |
|---|---|
| **Composées** : $P(A \cap B) = P(A)\,P(B \mid A)$ | un « et » qui s'enchaîne dans le temps (on suit une branche d'arbre) |
| **Probabilités totales** : $P(B) = \sum_i P(B \mid A_i)\,P(A_i)$ | l'évènement peut arriver par plusieurs chemins ($A_i$ = un SCE) : on additionne les branches |
| **Bayes** : $P(A \mid B) = \dfrac{P(B \mid A)\,P(A)}{P(B)}$ | on veut « remonter » : on connaît $P(B \mid A)$, on cherche $P(A \mid B)$ (test positif → malade ?) |
| **Indépendance** : $P(A \cap B) = P(A)\,P(B)$ | savoir $B$ ne change rien pour $A$ : $P(A \mid B) = P(A)$ |

!!! piege "Indépendants ≠ incompatibles"
    - **Incompatibles** : $A \cap B = \emptyset$, ils ne peuvent pas arriver ensemble.
    - **Indépendants** : $P(A \cap B) = P(A)P(B)$, l'un n'influence pas l'autre.
    - Deux évènements possibles et incompatibles ne sont **jamais** indépendants : si $A$ arrive, $B$ devient impossible.

!!! piege "$P(A \cap B) = P(A)P(B)$ seulement si indépendants"
    Sans indépendance donnée dans l'énoncé, $P(A \cap B)$ reste $P(A \cap B)$.

---

## Chapitre 3 — Variables aléatoires discrètes

### Variable, support, loi

- **Variable aléatoire** : un **nombre qui dépend du hasard**. Discrète = ses valeurs se listent (0, 1, 2…).
- **Support** $X(\Omega)$ : la liste des valeurs de $X$.

!!! piege "$\Omega$ ≠ $X(\Omega)$"
    Dé, $X = 1$ si pair, 0 sinon : $\Omega = \{1, \dots, 6\}$ (ce qui se passe), mais $X(\Omega) = \{0, 1\}$ (les valeurs de $X$).

- **Loi** : le tableau des valeurs avec leurs probas. **Vérifier une loi** : chaque proba $\ge 0$ et **la somme vaut 1**.
- **Fonction de répartition** : $F(x) = P(X \le x)$ = somme des probas des valeurs $\le x$. C'est un **escalier** de 0 à 1.
  Retrouver la loi depuis $F$ : $P(X = k) = F(k) - F(k-1)$ (la hauteur de la marche).

### Espérance et variance

| Formule | Ce qu'elle fait |
|---|---|
| $E(X) = \sum_k k \, P(X = k)$ | la **moyenne** de $X$ (valeur × proba, puis on additionne). Pas forcément une valeur possible (dé : 3,5) |
| **Transfert** : $E(g(X)) = \sum_k g(k)\, P(X = k)$ | calculer $E(X^2)$, $E(\sin X)$… **sans** chercher la loi de $g(X)$ : mêmes probas, on change la valeur |
| $V(X) = E(X^2) - E(X)^2$ | la **dispersion** autour de la moyenne. Toujours $\ge 0$ |
| $\sigma(X) = \sqrt{V(X)}$ | l'écart-type, dans la même unité que $X$ |
| $E(aX + b) = aE(X) + b$, $E(X + Y) = E(X) + E(Y)$ | toujours vrai (linéarité) |
| $V(aX + b) = a^2 V(X)$ | le $b$ disparaît (décaler ne disperse pas), le $a$ passe **au carré** |

!!! piege "$V$ n'est pas linéaire"
    $V(3X - 1) = 9\,V(X)$, **pas** $3V(X) - 1$. Et $V(-X) = V(X)$.

!!! example "Bernoulli (à savoir retrouver)"
    $X \in \{0, 1\}$ avec $P(X = 1) = p$ : $E(X) = p$, $E(X^2) = p$ (car $0^2 = 0$, $1^2 = 1$), donc $V(X) = p - p^2 = p(1-p)$.

### Couples de variables (tableau à double entrée)

Chaque case contient $P(X = i \text{ et } Y = j)$.

| Ce qu'on cherche | Comment |
|---|---|
| **Loi de $X$** (marge) | somme de chaque **ligne** (le total écrit au bord) |
| **Loi de $Y$** (marge) | somme de chaque **colonne** |
| **Conditionnelle** $P(X = i \mid Y = j)$ | **case ÷ marge de ce qu'on sait**. « Sachant $Y$ » → marge de la **colonne** ; « sachant $X$ » → marge de la **ligne** |
| **Indépendance** | chaque case = produit de ses deux marges. Pour **prouver** : **toutes** les cases. Pour **réfuter** : **une seule** case fausse suffit |
| $E(XY) = \sum x \, y \, P(X = x, Y = y)$ | case par case. Raccourci : seules les cases avec $x \ne 0$ **et** $y \ne 0$ comptent (les autres donnent 0). Les valeurs **négatives** comptent ! |

**Covariance** : $\operatorname{Cov}(X, Y) = E(XY) - E(X)E(Y)$. Est-ce que $X$ et $Y$ bougent ensemble ?
$\operatorname{Cov} > 0$ : ils montent ensemble. $\operatorname{Cov} < 0$ : sens inverse.

**Corrélation** : $\rho = \dfrac{\operatorname{Cov}(X, Y)}{\sigma(X)\,\sigma(Y)} \in [-1, 1]$. Elle mesure la **force** du lien (sans unité, contrairement à la covariance, qui change si on passe des m aux cm). $|\rho| = 1$ quand $Y = aX + b$ ($\rho = -1$ si $a < 0$).

| Propriété | À retenir |
|---|---|
| $V(X + Y) = V(X) + V(Y) + 2\operatorname{Cov}(X, Y)$ | la vraie formule ; sans le $2\operatorname{Cov}$ seulement si indépendantes |
| Indépendantes $\Rightarrow \operatorname{Cov} = 0$ | la réciproque est **fausse** |
| $\operatorname{Cov} \ne 0 \Rightarrow$ **pas** indépendantes | c'est le sens qui permet de conclure |
| $\operatorname{Cov}(aX + bY, Z) = a\operatorname{Cov}(X, Z) + b\operatorname{Cov}(Y, Z)$, $\operatorname{Cov}(X, X) = V(X)$, $\operatorname{Cov}(X, c) = 0$ | se développe comme un produit |
| Indicatrices : $E(\mathbb 1_A) = P(A)$, $E(\mathbb 1_A \mathbb 1_B) = P(A \cap B)$ | $\mathbb 1_A \mathbb 1_B = 1$ seulement si $A$ **et** $B$ |

### Les indicatrices en détail

!!! analogie "Une lampe attachée à un évènement"
    $\mathbb 1_A$ **s'allume** (vaut 1) si $A$ se réalise, et **reste éteinte** (vaut 0) sinon.

| Ce qu'on veut | Résultat | Pourquoi |
|---|---|---|
| Loi de $\mathbb 1_A$ | Bernoulli de paramètre $P(A)$ | elle ne vaut que 0 ou 1 |
| $E(\mathbb 1_A)$ | $P(A)$ | $0 \times (1 - P(A)) + 1 \times P(A)$ : l'espérance d'une lampe = la proba qu'elle s'allume |
| $V(\mathbb 1_A)$ | $P(A)\,(1 - P(A))$ | variance d'une Bernoulli |
| $\mathbb 1_A^2$ | $\mathbb 1_A$ | $0^2 = 0$ et $1^2 = 1$ |
| $\mathbb 1_A \times \mathbb 1_B$ | $\mathbb 1_{A \cap B}$ | vaut 1 **seulement si les deux** lampes sont allumées |
| $E(\mathbb 1_A \mathbb 1_B)$ | $P(A \cap B)$ | $= P(A)P(B)$ **seulement si** $A$ et $B$ sont indépendants |
| $\operatorname{Cov}(\mathbb 1_A, \mathbb 1_B)$ | $P(A \cap B) - P(A)P(B)$ | formule $E(XY) - E(X)E(Y)$ |

**À quoi ça sert : compter.** Additionner des lampes donne le **nombre** de lampes allumées, donc le nombre d'évènements réalisés :
$N = \mathbb 1_{A_1} + \mathbb 1_{A_2} + \mathbb 1_{A_3}$ = nombre de partiels validés. Par exemple, valider le 1 et le 3 mais rater le 2 donne $N = 1 + 0 + 1 = 2$.

!!! methode "Calculer avec $N$ = somme d'indicatrices"
    - $E(N) = P(A_1) + P(A_2) + P(A_3)$ : par **linéarité**, toujours vrai, **même sans indépendance**, et sans chercher la loi de $N$.
    - $V(N) = \sum P(A_i)(1 - P(A_i))$ **si** les $A_i$ sont indépendants. Sinon, on ajoute $2\operatorname{Cov}$ pour chaque paire.
    - $P(N = 0) = P(\overline{A_1} \cap \overline{A_2} \cap \overline{A_3})$ : aucune lampe allumée (produit des $1 - P(A_i)$ si indépendants).
    - Si les $n$ évènements sont **indépendants** et ont **tous la même proba $p$** : $N \sim \mathcal B(n, p)$ et $E(N) = np$. La binomiale, c'est compter des lampes identiques.

!!! example "Exemple : 3 partiels indépendants, $P(A_1) = 0{,}6$, $P(A_2) = 0{,}5$, $P(A_3) = 0{,}8$"
    - $E(N) = 0{,}6 + 0{,}5 + 0{,}8 = 1{,}9$. **Pas une binomiale** (probas différentes), donc pas de « $np$ ».
    - $V(N) = 0{,}6 \times 0{,}4 + 0{,}5 \times 0{,}5 + 0{,}8 \times 0{,}2 = 0{,}65$.
    - $P(N = 0) = 0{,}4 \times 0{,}5 \times 0{,}2 = 0{,}04$.
    - $E(\mathbb 1_{A_1}\mathbb 1_{A_2}) = P(A_1 \cap A_2) = 0{,}6 \times 0{,}5 = 0{,}3$ (indépendants).
    - Vérif par la loi de $N$ (long, à éviter) : $P(N = 1) = 0{,}26$, $P(N = 2) = 0{,}46$, $P(N = 3) = 0{,}24$, donc $E(N) = 0{,}26 + 2 \times 0{,}46 + 3 \times 0{,}24 = 1{,}9$ ✓.

### Lois usuelles discrètes

Le vrai travail : **reconnaître** la loi et **donner ses paramètres**.

| Loi | $X$ compte… | $P(X = k)$ | $E(X)$ | $V(X)$ |
|---|---|---|---|---|
| Uniforme $\{1, \dots, n\}$ | une valeur au hasard parmi $n$ équiprobables | $\dfrac1n$ | $\dfrac{n+1}{2}$ | :material-gift-outline: donnée |
| Bernoulli $\mathcal B(p)$ | 1 essai : succès (1) ou échec (0) | $P(X=1) = p$ | $p$ | $p(1-p)$ |
| Binomiale $\mathcal B(n, p)$ | le **nombre de succès** sur **$n$ essais** indépendants (n **fixé**) | $\binom nk p^k (1-p)^{n-k}$ | $np$ | :material-gift-outline: donnée |
| Binomiale négative $\mathcal{BN}(r, p)$ | le **nombre d'essais** pour obtenir **$r$ succès** ($r$ **fixé**) | $\binom{k-1}{r-1} p^r (1-p)^{k-r}$, $k \ge r$ | $\dfrac rp$ | :material-gift-outline: donnée |
| Poisson $\mathcal P(\lambda)$ | le **nombre d'évènements** sur une durée, de moyenne $\lambda$ (pas de « $n$ essais ») | $e^{-\lambda}\dfrac{\lambda^k}{k!}$ | $\lambda$ | :material-gift-outline: donnée |

!!! methode "Phrase de justification (binomiale)"
    « On répète $n$ fois, de façon **indépendante**, la même expérience à deux issues, de probabilité de succès $p$. $X$ compte le nombre de succès, donc $X \sim \mathcal B(n, p)$. »
    Le « succès », c'est **ce qu'on compte**, même si c'est une mauvaise chose (une image saccadée, une panne).

!!! piege "Toujours les deux paramètres"
    - 20 cartes avec remise, $X$ = nb de cœurs : $\mathcal B(20, \tfrac14)$, pas juste « binomiale $n = 20$ ».
    - Lancer jusqu'à obtenir **deux** 6 : $\mathcal{BN}(2, \tfrac16)$. $r = 2$ (nombre de succès voulus), $p = \frac16$ (proba d'un 6).
    - Attention si l'énoncé appelle une **proba** $r$ : dans $\mathcal{BN}(r, p)$, $r$ est un **nombre de succès**.

---

## Chapitre 4 — Variables aléatoires continues

### L'idée : la proba devient une aire

Une variable **continue** prend n'importe quelle valeur d'un intervalle (un temps, une taille). Il y a une infinité de valeurs, donc **chaque valeur précise a une proba nulle** : $P(X = a) = 0$. On ne demande plus « $X$ = combien ? » mais « $X$ **entre** combien et combien ? ».

!!! analogie "Le sable"
    On étale 1 kg de sable (la proba totale) sur les valeurs possibles.
    La **densité** $f(x)$, c'est l'**épaisseur** du sable en $x$. La proba que $X$ tombe entre $a$ et $b$, c'est la **quantité de sable** entre $a$ et $b$ : l'**aire** sous la courbe, donc une **intégrale**.

| Formule | Ce qu'elle fait |
|---|---|
| $f \ge 0$ et $\int_{-\infty}^{+\infty} f(x)\,dx = 1$ | **vérifier** une densité, ou **trouver la constante** $k$ (on écrit $\int f = 1$) |
| $P(a \le X \le b) = \int_a^b f(x)\,dx$ | une proba = une aire. Strict ou large, c'est pareil ($P(X = a) = 0$) |
| $F(x) = P(X \le x) = \int_{-\infty}^x f(t)\,dt$ | l'aire **à gauche** de $x$ |
| $P(a \le X \le b) = F(b) - F(a)$, $P(X > a) = 1 - F(a)$ | une fois $F$ connue, plus besoin d'intégrer |
| $f = F'$ | la densité est la dérivée de $F$ |

!!! piege "$f(x)$ n'est pas une probabilité"
    Elle peut dépasser 1. C'est l'**aire** qui est une proba.

!!! piege "On n'intègre que là où $f \ne 0$"
    Les bornes viennent du **support**, coupé au seuil de la question.
    $f(x) = \frac x2$ sur $[0, 2]$ : $P(X \le 1) = \int_0^1 \frac x2\,dx = \frac14$, pas $\int_{-\infty}^1$ de $\frac x2$ (qui ferait $+\infty$).

!!! piege "$X$ majuscule ≠ $x$ minuscule"
    $X$ est la variable aléatoire (inconnue). $x$ est un **nombre fixé**, le **seuil** de la question : là où on coupe l'aire. Dans $P(X > x) = e^{-\lambda x}$, « plus de 4 ans » donne $x = 4$.

### Espérance, variance, transfert

Mêmes idées qu'au chapitre 3, avec $\sum \to \int$ et $P(X = k) \to f(x)\,dx$ :

$$E(X) = \int x\,f(x)\,dx \qquad E(g(X)) = \int g(x)\,f(x)\,dx \qquad V(X) = E(X^2) - E(X)^2$$

Mêmes règles : $E(aX + b) = aE(X) + b$, $V(aX + b) = a^2V(X)$.

!!! tip "Astuce parité"
    Si $f$ est **paire** sur un support centré en 0 ($[-a, a]$ ou $\mathbb R$) : $E(X) = 0$ directement, par symétrie.

**Primitives utiles** : $c \to cx$ ; $x^n \to \frac{x^{n+1}}{n+1}$ ; $e^{-\lambda x} \to -\frac1\lambda e^{-\lambda x}$ ; $\sin \to -\cos$ ; $\cos \to \sin$ ; intégration par parties pour $x e^{-\lambda x}$.

Exemple type : $f(x) = c\,x^2$ sur $[0, 1]$ → $\int_0^1 c x^2 dx = \frac c3 = 1$ donc $c = 3$ ; $E(X) = \int_0^1 3x^3 dx = \frac34$.

### Loi uniforme $\mathcal U([a, b])$

Toutes les valeurs ont autant de chances : la densité est **plate** (un rectangle).

| | Formule | Pourquoi |
|---|---|---|
| Densité | $f(x) = \dfrac{1}{b-a}$ sur $[a, b]$, 0 ailleurs | largeur $b - a$, aire 1, donc hauteur $\frac{1}{b-a}$. C'est une **constante**, pas $\frac{x}{b-a}$ |
| Proba | largeur × hauteur | aire d'un rectangle |
| $F(x)$ | $\dfrac{x - a}{b - a}$ sur $[a, b]$ | largeur parcourue **depuis $a$** (le sable commence à $a$) / largeur totale |
| $E(X)$ | $\dfrac{a + b}{2}$ (**à savoir**) | sable plat : l'équilibre est au milieu |
| $V(X)$ | :material-gift-outline: donnée | |

Sur une **réunion** d'intervalles : $f = \dfrac{1}{\text{longueur totale}}$. Exemple : sur $[-3, -1] \cup [2, 4]$, $f = \frac14$.

### Loi exponentielle $\mathcal E(\lambda)$

Durées d'attente « sans usure » (panne, prochain client…). $X \ge 0$. Beaucoup de petites durées, de moins en moins de grandes.

| Ce que c'est | Formule | Quand l'utiliser |
|---|---|---|
| Densité | $f(x) = \lambda e^{-\lambda x}$ pour $x \ge 0$ | définir la loi, calculer une intégrale |
| **Gauche** : $P(X \le x) = F(x)$ | $1 - e^{-\lambda x}$ | « **avant** $x$ », « **moins** de $x$ » |
| **Droite** : $P(X > x)$ | $e^{-\lambda x}$ | « **après** $x$ », « **plus** de $x$ », « survivre » |
| Espérance | $E(X) = \dfrac1\lambda$ (**à savoir**) | durée moyenne |
| Variance | :material-gift-outline: donnée | |

!!! piege "Le paramètre $\lambda$"
    $\lambda$ est un **taux**. Durée **moyenne** de 2 ans → $E(X) = \frac1\lambda = 2$ → $\lambda = \frac12$ (pas 2).

!!! piege "Le « $1 -$ » de $F$"
    Pour l'exponentielle, le « $1 -$ » de $F(x) = 1 - e^{-\lambda x}$ fait partie de la formule de **gauche**. À droite, les deux « $1 -$ » s'annulent : il reste $e^{-\lambda x}$.

**Sans mémoire** : $P(X > t + s \mid X > t) = P(X > s)$. Un composant qui a tenu $t$ ans n'est pas « usé ».

### Loi normale $\mathcal N(\mu, \sigma)$

Mesures naturelles (taille, notes, cholestérol) : courbe en **cloche**. $\mu$ = le **centre** ($E(X) = \mu$), $\sigma$ = la **largeur** ($V(X) = \sigma^2$). Densité :material-gift-outline: donnée.

**Pourquoi centrer-réduire ?** L'aire sous la cloche ne se calcule pas à la main. On a une **table** (:material-gift-outline: donnée), mais seulement pour **une** cloche : $\mathcal N(0, 1)$. On s'y ramène :

$$Z = \frac{X - \mu}{\sigma} \sim \mathcal N(0, 1) \qquad P(X \le x) = \Phi\!\left(\frac{x - \mu}{\sigma}\right)$$

On divise par $\sigma$, **pas** par $\sigma^2$ (si on te donne la variance 100, alors $\sigma = 10$).
Le centrage-réduction ne sert **que** pour la normale : pour l'uniforme et l'exponentielle, on calcule l'aire directement.

| L'énoncé dit… | Tu écris |
|---|---|
| **moins de** $x$ (à gauche) | $\Phi(z)$ |
| **plus de** $x$ (à droite) | $1 - \Phi(z)$ |
| $z$ **négatif** (la table n'a que $z \ge 0$) | $\Phi(-z) = 1 - \Phi(z)$ |
| **entre** $a$ et $b$ | $\Phi(z_b) - \Phi(z_a)$ |

avec $z = \dfrac{\text{seuil} - \mu}{\sigma}$. Et $\Phi(0) = \frac12$.

!!! piege "Vérif de bon sens"
    Seuil **au-dessus** de $\mu$ → plus de 50 % en dessous. Seuil **en dessous** de $\mu$ → moins de 50 %.
    Notes $\mathcal N(10, 4)$ : $P(X < 14) = \Phi(1) = 0{,}841$ (pas $1 - \Phi(1)$ : c'est à gauche !).

!!! methode "Le sens inverse : retrouver $\mu$ et $\sigma$ à partir de pourcentages"
    1. Chaque pourcentage → un $\Phi$ → on lit le $z$ **à l'envers** dans la table → équation $\dfrac{\text{seuil} - \mu}{\sigma} = z$.
    2. Deux équations : on les **soustrait** pour éliminer $\mu$ et trouver $\sigma$, puis on en déduit $\mu$.

### Densité de $Y = g(X)$ (méthode de la fonction de répartition)

1. **Support** de $Y$.
2. Traduire $\{Y \le y\}$ en évènement sur $X$. Ex. : $X^2 \le y \iff -\sqrt y \le X \le \sqrt y$ ; $4 - \frac X3 \le u \iff X \ge 12 - 3u$ (le sens s'inverse avec le signe −).
3. Calculer $F_Y(y)$ avec $F_X$ ou des aires, **en découpant selon les valeurs de $y$**.
4. **Dériver** : $f_Y = F_Y'$. Vérifier que $F_Y$ est continue aux jonctions et vaut 1 à la fin.

### Couples de variables continues

C'est le tableau du chapitre 3 en continu : la **densité conjointe** $f(x, y)$ est une surface au-dessus du plan.

| Chapitre 3 (tableau) | Chapitre 4 (densité conjointe) |
|---|---|
| somme des cases = 1 | $\iint f(x, y)\,dx\,dy = 1$ |
| proba = somme des cases concernées | proba = $\iint f$ **sur la zone** concernée |
| marge = somme de la ligne | $f_X(x) = \int f(x, y)\,dy$ (on « intègre $y$ ») |
| indépendance : case = produit des marges | $f(x, y) = f_X(x)\,f_Y(y)$ |

**Deux sens** : si on te **donne** $f(x, y)$, tu intègres pour avoir $f_X$. Si on te donne les lois de $X$ et $Y$ **indépendantes**, tu **multiplies** : $f(x, y) = f_X(x)\,f_Y(y)$, en précisant la zone où elle n'est pas nulle.

!!! methode "Calculer $P((X, Y) \in \text{zone})$"
    1. Écrire $f(x, y)$ et sa zone non nulle.
    2. **Dessiner** la zone demandée ($x < y$, $|x - y| < 5$…).
    3. **Bornes** : on fixe une variable, l'autre varie entre deux limites (intégrale intérieure) ; puis la première varie sur tout son intervalle (intégrale extérieure).
    4. Intégrer l'intérieur, puis l'extérieur. Rappels : $\int$ d'une densité sur tout son support $= 1$ ; $e^{-\dots} \to 0$ en $+\infty$.

!!! example "Exemple du cours : $X \sim \mathcal E(\frac{1}{15})$, $Y \sim \mathcal E(\frac{1}{30})$ indépendantes"
    - $f(x, y) = \frac{1}{450} e^{-x/15 - y/30}$ pour $x \ge 0$ et $y \ge 0$, 0 sinon.
    - $P(X < Y) = \int_0^{+\infty} \left[\int_0^y \tfrac{1}{15} e^{-x/15} dx\right] \tfrac{1}{30} e^{-y/30} dy$.
    - Intérieur : $1 - e^{-y/15}$ (c'est $F_X(y)$).
    - Extérieur : $\int_0^{\infty} \tfrac1{30}e^{-y/30}dy - \int_0^{\infty}\tfrac1{30}e^{-y/10}dy = 1 - \tfrac13 = \tfrac23$.
    - Logique : la 1ʳᵉ personne répond en 15 min en moyenne, la 2ᵉ en 30 min.
    - $P(|X - Y| < 5)$ : la zone est une bande $x - 5 < y < x + 5$ ; on découpe $x \in [0, 5]$ ($y$ de 0 à $x + 5$) et $x > 5$ ($y$ de $x - 5$ à $x + 5$).

### Indépendantes ou pas ? Ce qu'il faut écrire

!!! methode "Cas 1 : l'énoncé dit qu'elles sont indépendantes (le plus fréquent)"
    On ne démontre rien, on **cite l'énoncé** et on utilise la conséquence :

    > « D'après l'énoncé, $X$ et $Y$ sont **indépendantes**, donc $f_{X,Y}(x, y) = f_X(x) \times f_Y(y)$. »

    En discret : « … donc $P(X = i, Y = j) = P(X = i)\,P(Y = j)$ ». Pour des évènements : « … donc $P(A \cap B) = P(A)\,P(B)$ ».
    Les mots à repérer : « **indépendants** », « **indépendamment** des autres », « tirages **avec remise** ».

!!! methode "Cas 2 : on te demande de prouver qu'elles sont indépendantes"
    - **Discret** : calculer les marges, puis vérifier que **chaque case** vaut le produit de ses marges : $P(X = i, Y = j) = P(X = i)\,P(Y = j)$ **pour tous** $i, j$.
    - **Continu** : calculer $f_X$ et $f_Y$ (en intégrant $f_{X,Y}$), puis vérifier que $f_{X,Y}(x, y) = f_X(x)\,f_Y(y)$ **pour tous** $x, y$.
    - Conclusion à écrire : « $f_{X,Y} = f_X \times f_Y$ pour tous $(x, y)$, donc $X$ et $Y$ sont indépendantes. »

!!! methode "Cas 3 : prouver qu'elles ne sont PAS indépendantes (un seul contre-exemple suffit)"
    - **Une case** (discret) ou **un point** (continu) où le produit des marges ne marche pas.
    - Ou bien $\operatorname{Cov}(X, Y) \ne 0$ (puisque indépendantes $\Rightarrow$ Cov $= 0$).
    - Ou bien le **support n'est pas un rectangle** (triangle, disque…) : il existe un point où $f_X(x) > 0$ et $f_Y(y) > 0$ mais $f_{X,Y}(x, y) = 0$, donc le produit ne peut pas être égal.

!!! piege "$\operatorname{Cov} = 0$ ne suffit pas pour dire « indépendantes »"
    Pour **prouver** l'indépendance, il faut le produit **partout**. Une covariance nulle ne permet de rien conclure.

### Quand $X$ et $Y$ ne sont pas indépendantes

On ne peut **plus** multiplier les densités : l'énoncé **donne directement** $f_{X,Y}(x, y)$ (ou le tableau en discret), et on travaille avec. La méthode des probas reste la même (zone, bornes, intégrale double), mais on intègre **la densité donnée**.

!!! example "Exemple 1 : densité uniforme sur un triangle"
    $f(x, y) = 2$ si $0 \le x \le y \le 1$, 0 sinon. (Aire du triangle $\frac12$, hauteur 2, donc volume 1 ✓.)

    - **Marges** (on intègre l'autre variable **dans les limites du triangle**) :
      $f_X(x) = \int_x^1 2\,dy = 2(1 - x)$ sur $[0, 1]$ ; $\quad f_Y(y) = \int_0^y 2\,dx = 2y$ sur $[0, 1]$.
    - **Pas indépendantes** : au point $(0{,}9\,;\,0{,}1)$, $f(x, y) = 0$ (hors du triangle) alors que $f_X(0{,}9) \times f_Y(0{,}1) = 0{,}2 \times 0{,}2 \ne 0$.
      En clair : si $Y$ est petit, $X$ est forcément encore plus petit, donc $Y$ renseigne sur $X$.
    - **Covariance** : $E(X) = \int_0^1 x \cdot 2(1 - x)\,dx = \frac13$, $E(Y) = \int_0^1 y \cdot 2y\,dy = \frac23$,
      $E(XY) = \int_0^1 \int_0^y 2xy\,dx\,dy = \int_0^1 y^3\,dy = \frac14$, donc $\operatorname{Cov} = \frac14 - \frac29 = \frac1{36} > 0$.

!!! example "Exemple 2 : support rectangle, mais densité qui ne se sépare pas"
    $f(x, y) = x + y$ sur $[0, 1]^2$, 0 sinon.

    - $f_X(x) = \int_0^1 (x + y)\,dy = x + \frac12$, et de même $f_Y(y) = y + \frac12$.
    - $f_X(x)\,f_Y(y) = \left(x + \frac12\right)\left(y + \frac12\right) \ne x + y$. Par exemple en $(0, 0)$ : $\frac14 \ne 0$. **Pas indépendantes.**
    - Une proba, par exemple $P(X \le \frac12, Y \le \frac12) = \int_0^{1/2}\int_0^{1/2} (x + y)\,dx\,dy = \frac18$.

!!! tip "Le test rapide pour deviner"
    Indépendantes $\Rightarrow$ le support est un **rectangle** **et** $f_{X,Y}$ s'écrit (morceau en $x$) × (morceau en $y$), comme $\frac1{450}e^{-x/15}e^{-y/30}$.
    Un triangle, un disque, ou un $x + y$ qui ne se sépare pas : **pas indépendantes**. Au DE, on le **prouve** ensuite avec un point ou la covariance.

### Moyenne empirique et TCL (vus dans le projet)

$X_1, \dots, X_n$ indépendantes, même loi ($\mu$, $\sigma$), $M_n = \frac{X_1 + \dots + X_n}{n}$ :

- $E(M_n) = \mu$ (la moyenne ne bouge pas) ;
- $V(M_n) = \frac{\sigma^2}{n}$, donc $\sigma(M_n) = \frac{\sigma}{\sqrt n}$ (elle se resserre). Démonstration : $V(X_1 + \dots + X_n) = n\sigma^2$ par indépendance, et le $\frac1n$ sort **au carré**.
- **TCL** : $Z_n = \dfrac{M_n - \mu}{\sigma / \sqrt n}$ suit à peu près $\mathcal N(0, 1)$ pour $n$ grand, **quelle que soit la loi de départ**.

---

## Corrigé guidé du DE 2025-2026

### Ex. 1 (6 pts) — Moteur de jeu vidéo

$X \sim \mathcal E(\lambda)$ (physique), $Y \sim \mathcal E(\nu)$ (rendu), indépendants.

**a)** Image saccadée = **au moins un** temps dépasse $s$.

1. Évènements : $A = \{X > s\}$, $B = \{Y > s\}$, saccadée $= A \cup B$.
2. Au moins un → contraire (De Morgan) : $p = 1 - P(X \le s \text{ et } Y \le s)$.
3. Indépendants → produit : $p = 1 - P(X \le s)\,P(Y \le s)$.
4. « $\le s$ » = gauche = $F$ : $\boxed{p = 1 - (1 - e^{-\lambda s})(1 - e^{-\nu s})}$.

!!! piege "Ne jamais recopier une formule d'un exo à l'autre"
    Disques durs qui tombent en panne si **au moins un meurt avant 1 an** : le contraire est « les deux **survivent** plus d'1 an », donc à **droite** : $p = 1 - e^{-\lambda_1} e^{-\lambda_2}$. Toujours se demander « avant ou après ? ».

**b)** $S$ = nb d'images saccadées dans un paquet de $g$. Chaque image est un essai, « saccadée » est le succès (proba $p$), indépendance donnée : $S \sim \mathcal B(g, p)$.
$r = P(S \ge 2) = 1 - P(S = 0) - P(S = 1)$ ($S$ entier, donc $S < 2 \iff S \in \{0, 1\}$) :

$$\boxed{r = 1 - (1-p)^g - g\,p\,(1-p)^{g-1}}$$

On garde $p$ (la question demande « en fonction de $p$ et $g$ »).

**c)** $N$ = nb de paquets jusqu'au 3ᵉ paquet rejeté : on compte des essais jusqu'à 3 succès de proba $r$, donc $N \sim \mathcal{BN}(3, r)$ et $E(N) = \frac3r$. Un paquet dure $\frac gf$ secondes :

$$\boxed{\Delta = \frac3r \times \frac gf = \frac{3g}{r f}}$$

**d)** Calculatrice : $p \approx 0{,}0020$ ; $r \approx 0{,}017$ ; $\Delta \approx 288$ s, soit environ 4,8 min.

### Ex. 2 (4 pts) — Covariance d'indicatrices

Prouver $\operatorname{Cov}(X_A, X_B) \ge 0 \iff P(A \mid B) \ge P(A)$.

1. $X_A \sim$ Bernoulli de paramètre $P(A)$, donc $E(X_A) = P(A)$ ; de même $E(X_B) = P(B)$.
2. $X_A X_B = 1$ si et seulement si $A$ **et** $B$ se réalisent, donc $E(X_A X_B) = P(A \cap B)$ (et **pas** $P(A)P(B)$ : rien ne dit qu'ils sont indépendants).
3. $\operatorname{Cov}(X_A, X_B) = P(A \cap B) - P(A)P(B)$.
4. $\operatorname{Cov} \ge 0 \iff P(A \cap B) \ge P(A)P(B) \iff \dfrac{P(A \cap B)}{P(B)} \ge P(A)$ (**car $P(B) > 0$**, le sens ne change pas) $\iff P(A \mid B) \ge P(A)$.

Sens : covariance positive = savoir $B$ rend $A$ plus probable.

### Ex. 3 (3 pts) — Le péage

**a)** $X_k$ = **nombre de conducteurs** au guichet $k$ (valeurs de 0 à $N$, ce n'est **pas** un numéro de guichet). Chaque conducteur est un essai, « choisit le guichet $k$ » est le succès, de proba $\frac1n$, indépendance donnée :
$X_k \sim \mathcal B\!\left(N, \frac1n\right)$, $E(X_k) = \frac Nn$, $V(X_k) = N \cdot \frac1n \left(1 - \frac1n\right)$.

**b)** $n = 2$ : chaque voiture va forcément à l'un des deux guichets, donc $X_1 + X_2 = N$, soit $X_2 = -X_1 + N$ (forme $aX + b$ avec $a = -1 < 0$). Donc $\rho(X_1, X_2) = -1$.
Par le calcul : $\operatorname{Cov}(X_1, N - X_1) = -V(X_1)$ et $\sigma(X_2) = \sigma(X_1)$, donc $\rho = -1$.

### Ex. 4 (6 pts) — Uniforme sur $[-3, -1] \cup [2, 4]$

**a)** Longueur totale $2 + 2 = 4$ : $f_Y(y) = \frac14$ sur $[-3, -1] \cup [2, 4]$, 0 sinon.

**b)** $|Y| \le 3 \iff -3 \le Y \le 3$ : morceaux $[-3, -1]$ (longueur 2) et $[2, 3]$ (longueur 1), aire $\frac34$.
« $Y \ge 0$ et $|Y| \le 3$ » $= [2, 3]$, aire $\frac14$. Donc $P(Y \ge 0 \mid |Y| \le 3) = \dfrac{1/4}{3/4} = \dfrac13$.

**c)** $Z = Y^2$, support $[1, 16]$. $F_Z(z) = P(-\sqrt z \le Y \le \sqrt z)$, en longueurs :

| $z$ | $F_Z(z)$ | $f_Z(z)$ |
|---|---|---|
| $1 \le z \le 4$ | $\frac{\sqrt z - 1}{4}$ (bloc de gauche seulement) | $\frac{1}{8\sqrt z}$ |
| $4 \le z \le 9$ | $\frac{2\sqrt z - 3}{4}$ (les deux blocs) | $\frac{1}{4\sqrt z}$ |
| $9 \le z \le 16$ | $\frac{\sqrt z}{4}$ (bloc de gauche entier) | $\frac{1}{8\sqrt z}$ |

0 ailleurs. Vérif : $F_Z(4) = \frac14$, $F_Z(9) = \frac34$, $F_Z(16) = 1$ ✓.

**d)** Transfert (le sujet écrit $\sin(X)$, c'est $\sin(Y)$) : $E(\sin Y) = \frac14 \int_{-3}^{-1} \sin y\,dy + \frac14 \int_2^4 \sin y\,dy = \frac14(\cos 3 - \cos 1 + \cos 2 - \cos 4) \approx -0{,}32$.

### Ex. 5 (3 pts) — Cholestérol, normale à l'envers

$X \sim \mathcal N(\mu, \sigma)$. Données : $\Phi(0{,}2) \approx 0{,}579$, $\Phi(1{,}7) \approx 0{,}955$.

1. 57,9 % en dessous de 165 (gauche) : $\Phi\!\left(\frac{165 - \mu}{\sigma}\right) = 0{,}579 = \Phi(0{,}2)$, donc $165 - \mu = 0{,}2\sigma$.
2. 4,5 % au-dessus de 180 (droite) : $1 - \Phi\!\left(\frac{180 - \mu}{\sigma}\right) = 0{,}045$, donc $\Phi(\dots) = 0{,}955 = \Phi(1{,}7)$, donc $180 - \mu = 1{,}7\sigma$.
3. (2) − (1) : $15 = 1{,}5\sigma$, donc $\sigma = 10$, puis $\mu = 165 - 2 = 163$. Vérif : $\frac{180 - 163}{10} = 1{,}7$ ✓.

---

## Check-list des pièges

- [ ] « Au moins un » → $1 - P(\text{aucun})$.
- [ ] $P(A \cap B) = P(A)P(B)$ **seulement** si indépendants. Indépendance donnée → la citer (« d'après l'énoncé… »). Pas indépendantes → on utilise la densité ou le tableau **donnés**, on ne multiplie pas.
- [ ] Conditionnel = case ÷ marge de **ce qu'on sait** (après la barre).
- [ ] $V(aX + b) = a^2 V(X)$, pas $aV(X) + b$.
- [ ] $\operatorname{Cov} = 0$ ne prouve pas l'indépendance ; $\operatorname{Cov} \ne 0$ prouve la dépendance.
- [ ] Lois : **toujours** les deux paramètres, et le « succès » = ce qu'on compte.
- [ ] $\mathcal E(\lambda)$ = loi exponentielle ; $E(X)$ = espérance. $\lambda = \frac{1}{\text{moyenne}}$.
- [ ] Exponentielle : gauche $1 - e^{-\lambda x}$, droite $e^{-\lambda x}$. Remplacer $x$ par le seuil de l'énoncé.
- [ ] Normale : gauche $\Phi$, droite $1 - \Phi$, $z$ négatif → $1 - \Phi(-z)$. Diviser par $\sigma$, pas $\sigma^2$.
- [ ] Uniforme : $f = \frac{1}{b - a}$ est une **constante**.
- [ ] On n'intègre que là où $f \ne 0$.
- [ ] Toujours aller jusqu'au **nombre final** sur la copie, et vérifier qu'une proba est entre 0 et 1.
