---
title: "Formulaire — Probabilités"
description: "Toutes les formules des 4 chapitres de probabilités, avec ce qui est donné au DE du 17 décembre."
---

# Formulaire — Probabilités

Uniquement les formules des **4 chapitres**, dans l'ordre du poly. Les explications sont dans la
[fiche CE](fiche-ce-chapitres-1-3.md) et les [notes de cours](../cours/index.md).

!!! info "DE du jeudi 17 décembre 2026 (13h50-15h40)"
    Le DE porte sur les quatre chapitres. D'après le message du prof (14/12), sont **donnés le jour du DE**,
    donc inutiles à apprendre : les **variances** des lois uniformes (discrète et continue), binomiale,
    binomiale négative, Poisson et exponentielle, la **densité de la loi normale** et la **table de $\Phi$**.
    Tout le reste de ce formulaire est **à connaître**. Les formules données sont marquées :material-gift-outline:.

## Chapitre 1 — Espace probabilisé

| | Formule |
|---|---|
| Complémentaire | $P(\overline{A}) = 1 - P(A)$ |
| Impossible, certain | $P(\emptyset) = 0$, $\quad P(\Omega) = 1$, $\quad 0 \le P(A) \le 1$ |
| Inclusion | $A \subset B \Rightarrow P(A) \le P(B)$ |
| Réunion | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ |
| Incompatibles ($A \cap B = \emptyset$) | $P(A \cup B) = P(A) + P(B)$ |
| « $A$ mais pas $B$ » | $P(A \cap \overline{B}) = P(A) - P(A \cap B)$ |
| Exactement un des deux | $P\big((A \cap \overline{B}) \cup (\overline{A} \cap B)\big) = P(A) + P(B) - 2P(A \cap B)$ |
| De Morgan | $\overline{A \cup B} = \overline{A} \cap \overline{B}$, $\quad \overline{A \cap B} = \overline{A} \cup \overline{B}$ |
| Ni $A$ ni $B$ | $P(\overline{A} \cap \overline{B}) = 1 - P(A \cup B)$ |
| Uniforme ($\Omega$ fini) | $P(A) = \dfrac{\operatorname{card} A}{\operatorname{card} \Omega}$ |
| Boole | $P\big(\bigcup_{i=1}^n A_i\big) \le \sum_{i=1}^n P(A_i)$ |
| Bonferroni | $P(A \cap B) \ge P(A) + P(B) - 1$ |
| Encadrement | $\max\big(0,\, P(A) + P(B) - 1\big) \le P(A \cap B) \le \min\big(P(A), P(B)\big)$ |

**Poincaré, 3 évènements**

$$
P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(A \cap C) - P(B \cap C) + P(A \cap B \cap C)
$$

**Poincaré, $n$ évènements**

$$
P\Big(\bigcup_{i=1}^n A_i\Big) = \sum_{k=1}^n (-1)^{k+1} \sum_{1 \le i_1 < \dots < i_k \le n} P(A_{i_1} \cap \dots \cap A_{i_k})
$$

**Système complet d'évènements** $(A_1, \dots, A_n)$ : $\;\bigcup_i A_i = \Omega\;$ et $\;A_i \cap A_j = \emptyset$ pour $i \ne j$.

**Dénombrement utile**

| | Formule |
|---|---|
| Combinaisons | $\dbinom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$ |
| Arrangements | $A_n^k = \dfrac{n!}{(n-k)!}$ |
| Permutations | $n!$ |
| Binôme de Newton | $(a + b)^n = \sum_{k=0}^n \dbinom{n}{k} a^k b^{n-k}$ |

## Chapitre 2 — Probabilités conditionnelles

| | Formule |
|---|---|
| Définition ($P(F) > 0$) | $P(E \mid F) = \dfrac{P(E \cap F)}{P(F)}$ |
| Contraire | $P(\overline{E} \mid F) = 1 - P(E \mid F)$ |
| Multiplication | $P(E \cap F) = P(F)\,P(E \mid F) = P(E)\,P(F \mid E)$ |
| Multiplication, 3 évènements | $P(E_1 \cap E_2 \cap E_3) = P(E_1)\,P(E_2 \mid E_1)\,P(E_3 \mid E_1 \cap E_2)$ |
| Indépendance | $P(E \cap F) = P(E)\,P(F)$ $\iff$ $P(E \mid F) = P(E)$ |
| Indépendance et contraires | $E, F$ indép. $\iff$ $E, \overline{F}$ indép. $\iff$ $\overline{E}, \overline{F}$ indép. |
| Indépendance (tableau) | $P(E \cap F)\,P(\overline{E} \cap \overline{F}) = P(E \cap \overline{F})\,P(\overline{E} \cap F)$ |

**Trois évènements indépendants** : les 3 couples ET le triplet.

$$
P(E \cap F) = P(E)P(F),\quad P(E \cap G) = P(E)P(G),\quad P(F \cap G) = P(F)P(G),\quad P(E \cap F \cap G) = P(E)P(F)P(G)
$$

**Probabilités totales** ($A_1, \dots, A_n$ système complet)

$$
P(E) = \sum_{i=1}^n P(E \mid A_i)\,P(A_i)
\qquad\text{cas de 2 :}\qquad
P(E) = P(E \mid A)P(A) + P(E \mid \overline{A})P(\overline{A})
$$

**Bayes**

$$
P(A_j \mid E) = \frac{P(E \mid A_j)\,P(A_j)}{\sum_{i=1}^n P(E \mid A_i)\,P(A_i)}
\qquad\text{cas de 2 :}\qquad
P(A \mid E) = \frac{P(E \mid A)P(A)}{P(E \mid A)P(A) + P(E \mid \overline{A})P(\overline{A})}
$$

**Tableau de contingence** (effectifs) : $P(A) = \dfrac{n_A}{n}$, $\quad P(A \cap B) = \dfrac{n_{A \cap B}}{n}$, $\quad P(A \mid B) = \dfrac{n_{A \cap B}}{n_B}$.

**Série géométrique** (jeux « jusqu'à ce que ») : $\displaystyle\sum_{k=0}^{+\infty} q^k = \frac{1}{1 - q}$ pour $|q| < 1$.

## Chapitre 3 — Variables aléatoires discrètes

### Loi et fonction de répartition

| | Formule |
|---|---|
| Loi | $p_i = P(X = x_i)$, $\quad \sum_i p_i = 1$ |
| Fonction de répartition | $F(x) = P(X \le x) = \sum_{x_i \le x} P(X = x_i)$ |
| Loi depuis $F$ (valeurs entières) | $P(X = k) = F(k) - F(k - 1)$ |
| Intervalle | $P(x_i \le X \le x_j) = \sum_{k=i}^{j} p_k$ |
| $Y = g(X)$ | $P(Y = y) = \sum_{x \,:\, g(x) = y} P(X = x)$ |

### Espérance, variance, écart-type

| | Formule |
|---|---|
| Espérance | $E(X) = \sum_x x\,P(X = x)$ |
| Transfert | $E\big(g(X)\big) = \sum_x g(x)\,P(X = x)$ |
| Linéarité | $E(aX + bY) = aE(X) + bE(Y)$, $\quad E(b) = b$ |
| Variance | $V(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$ |
| Variance affine | $V(aX + b) = a^2\,V(X)$ |
| Écart-type | $\sigma(X) = \sqrt{V(X)}$, $\quad \sigma(aX + b) = \lvert a \rvert\,\sigma(X)$ |
| Centrée réduite | $Z = \dfrac{X - E(X)}{\sigma(X)}$ : $\; E(Z) = 0$, $V(Z) = 1$ |
| Moments | $m_n = E(X^n)$, $\quad \mu_n = E\big((X - E(X))^n\big)$ |

### Couples de variables

| | Formule |
|---|---|
| Loi conjointe | $P(X = x, Y = y)$, $\quad \sum_{x, y} P(X = x, Y = y) = 1$ |
| Lois marginales | $P(X = x) = \sum_y P(X = x, Y = y)$, $\quad P(Y = y) = \sum_x P(X = x, Y = y)$ |
| Loi conditionnelle | $P(X = x \mid Y = y) = \dfrac{P(X = x, Y = y)}{P(Y = y)}$ |
| Indépendance | $P(X = x, Y = y) = P(X = x)\,P(Y = y)$ pour **tous** $(x, y)$ |
| Transfert (couple) | $E\big(g(X, Y)\big) = \sum_{x, y} g(x, y)\,P(X = x, Y = y)$ |
| $E(XY)$ | $E(XY) = \sum_{x, y} xy\,P(X = x, Y = y)$ |
| Indépendantes | $E(XY) = E(X)\,E(Y)$ |

### Covariance et corrélation

| | Formule |
|---|---|
| Covariance | $\operatorname{Cov}(X, Y) = E(XY) - E(X)\,E(Y)$ |
| Avec soi-même | $\operatorname{Cov}(X, X) = V(X)$ |
| Symétrie | $\operatorname{Cov}(X, Y) = \operatorname{Cov}(Y, X)$ |
| Bilinéarité | $\operatorname{Cov}(aX + bY, Z) = a\operatorname{Cov}(X, Z) + b\operatorname{Cov}(Y, Z)$ |
| Constante | $\operatorname{Cov}(X, b) = 0$ |
| Variance d'une somme | $V(X + Y) = V(X) + V(Y) + 2\operatorname{Cov}(X, Y)$ |
| Variance d'une différence | $V(X - Y) = V(X) + V(Y) - 2\operatorname{Cov}(X, Y)$ |
| Combinaison | $V(aX + bY) = a^2V(X) + b^2V(Y) + 2ab\operatorname{Cov}(X, Y)$ |
| Indépendantes | $\operatorname{Cov}(X, Y) = 0$ et $V(X + Y) = V(X) + V(Y)$ |
| Corrélation | $\rho(X, Y) = \dfrac{\operatorname{Cov}(X, Y)}{\sigma(X)\,\sigma(Y)}$, $\quad -1 \le \rho \le 1$ |
| $\lvert\rho\rvert = 1$ | $Y = aX + b$ ($\rho = 1$ si $a > 0$, $\rho = -1$ si $a < 0$) |
| Indicatrices | $\operatorname{Cov}(\mathbb 1_A, \mathbb 1_B) = P(A \cap B) - P(A)P(B)$ |

!!! piege "Sens unique"
    $X, Y$ indépendantes $\Rightarrow \operatorname{Cov}(X, Y) = 0$. La réciproque est **fausse**.
    $\operatorname{Cov}(X, Y) \ne 0 \Rightarrow$ pas indépendantes.

### Moyenne empirique

$X_1, \dots, X_n$ indépendantes, même loi, d'espérance $\mu$ et d'écart-type $\sigma$ ; $\;\overline{X}_n = \dfrac{1}{n}\sum_{i=1}^n X_i$.

$$
E(\overline{X}_n) = \mu
\qquad
V(\overline{X}_n) = \frac{\sigma^2}{n}
\qquad
\sigma(\overline{X}_n) = \frac{\sigma}{\sqrt{n}}
\qquad
\operatorname{Cov}(\overline{X}_n, X_k) = \frac{\sigma^2}{n}
$$

### Lois usuelles discrètes

| Loi | $X(\Omega)$ | $P(X = k)$ | $E(X)$ | $V(X)$ |
|---|---|---|---|---|
| Uniforme $\mathcal U([\![1, n]\!])$ | $[\![1, n]\!]$ | $\dfrac{1}{n}$ | $\dfrac{n + 1}{2}$ | $\dfrac{n^2 - 1}{12}$ :material-gift-outline: |
| Bernoulli $\mathcal B(p)$ | $\{0, 1\}$ | $P(X = 1) = p$ | $p$ | $p(1 - p)$ |
| Binomiale $\mathcal B(n, p)$ | $[\![0, n]\!]$ | $\dbinom{n}{k} p^k (1 - p)^{n - k}$ | $np$ | $np(1 - p)$ :material-gift-outline: |
| Binomiale négative $\mathcal{BN}(r, p)$ | $[\![r, +\infty[\![$ | $\dbinom{k - 1}{r - 1} p^r (1 - p)^{k - r}$ | $\dfrac{r}{p}$ | $\dfrac{r(1 - p)}{p^2}$ :material-gift-outline: |
| Géométrique ($r = 1$) | $\mathbb N^*$ | $(1 - p)^{k - 1} p$ | $\dfrac{1}{p}$ | $\dfrac{1 - p}{p^2}$ :material-gift-outline: |
| Poisson $\mathcal P(\lambda)$ | $\mathbb N$ | $e^{-\lambda} \dfrac{\lambda^k}{k!}$ | $\lambda$ | $\lambda$ :material-gift-outline: |

**Reconnaître la loi** (le formulaire ne le fait pas pour toi) :

| $X$ compte… | Loi |
|---|---|
| une valeur tirée au hasard parmi $n$ équiprobables | Uniforme |
| le nombre de succès sur $n$ essais indépendants de même proba $p$ | Binomiale $\mathcal B(n, p)$ |
| le nombre d'essais nécessaires pour obtenir $r$ succès | Binomiale négative $\mathcal{BN}(r, p)$ |
| le nombre d'évènements rares sur une durée ou une zone, de moyenne $\lambda$ | Poisson $\mathcal P(\lambda)$ |

| Propriété | Formule |
|---|---|
| Somme de binomiales indépendantes | $\mathcal B(n, p) + \mathcal B(m, p) = \mathcal B(n + m, p)$ |
| Somme de Poisson indépendantes | $\mathcal P(\lambda) + \mathcal P(\theta) = \mathcal P(\lambda + \theta)$ |
| Approximation | $\mathcal B(n, p) \approx \mathcal P(np)$ si $n$ grand, $p$ petit |
| Géométrique | $P(X > k) = (1 - p)^k$ |

**Sommes utiles**

$$
\sum_{k=1}^n k = \frac{n(n + 1)}{2}
\qquad
\sum_{k=1}^n k^2 = \frac{n(n + 1)(2n + 1)}{6}
\qquad
\sum_{k=0}^{+\infty} \frac{\lambda^k}{k!} = e^{\lambda}
$$

## Chapitre 4 — Variables aléatoires continues

!!! tip "Discret → continu"
    $P(X = x_i) \to f(x)\,dx$, $\quad \sum \to \int$. Toutes les règles de calcul du chapitre 3
    (linéarité, $V(aX + b)$, covariance…) restent vraies.

### Densité et fonction de répartition

| | Formule |
|---|---|
| Densité | $f \ge 0$ et $\displaystyle\int_{-\infty}^{+\infty} f(x)\,dx = 1$ |
| Probabilité | $P(X \in B) = \displaystyle\int_B f(x)\,dx$, $\quad P(a \le X \le b) = \displaystyle\int_a^b f(x)\,dx$ |
| Un point | $P(X = a) = 0$, donc $P(X < a) = P(X \le a)$ |
| Fonction de répartition | $F(x) = P(X \le x) = \displaystyle\int_{-\infty}^{x} f(t)\,dt$ |
| Avec $F$ | $P(a \le X \le b) = F(b) - F(a)$, $\quad P(X > a) = 1 - F(a)$ |
| Densité depuis $F$ | $f = F'$ |
| Conditionnement | $P(X \in A \mid X \in B) = \dfrac{P(X \in A \cap B)}{P(X \in B)}$ |

!!! piege "Une densité n'est pas une probabilité"
    $f(x)$ peut dépasser 1. C'est l'**aire** sous la courbe qui est une probabilité.

**Densité de $Y = g(X)$** (méthode de la fonction de répartition)

1. Trouver le support de $Y$.
2. Écrire $\{Y \le y\}$ comme un évènement sur $X$. Exemple : $\{X^2 \le y\} = \{-\sqrt y \le X \le \sqrt y\}$ pour $y \ge 0$.
3. En déduire $F_Y(y)$ avec $F_X$ ou une intégrale de $f_X$.
4. Dériver : $f_Y = F_Y'$.

### Espérance, variance

| | Formule |
|---|---|
| Espérance | $E(X) = \displaystyle\int_{-\infty}^{+\infty} x\,f(x)\,dx$ |
| Transfert | $E\big(g(X)\big) = \displaystyle\int_{-\infty}^{+\infty} g(x)\,f(x)\,dx$ |
| Variance | $V(X) = E(X^2) - E(X)^2$, $\quad E(X^2) = \displaystyle\int x^2 f(x)\,dx$ |
| Règles | $E(aX + b) = aE(X) + b$, $\quad V(aX + b) = a^2 V(X)$ |

### Couples de variables continues

| | Formule |
|---|---|
| Densité conjointe | $P\big((X, Y) \in C\big) = \displaystyle\iint_C f_{X,Y}(x, y)\,dx\,dy$, $\quad \iint f_{X,Y} = 1$ |
| Marginales | $f_X(x) = \displaystyle\int_{-\infty}^{+\infty} f_{X,Y}(x, y)\,dy$, $\quad f_Y(y) = \displaystyle\int_{-\infty}^{+\infty} f_{X,Y}(x, y)\,dx$ |
| Indépendance | $f_{X,Y}(x, y) = f_X(x)\,f_Y(y)$ pour tous $x, y$ |
| Transfert (couple) | $E\big(g(X, Y)\big) = \displaystyle\iint g(x, y)\,f_{X,Y}(x, y)\,dx\,dy$ |
| Indépendantes | $P(X \in A,\ Y \in B) = P(X \in A)\,P(Y \in B)$ |

### Lois usuelles continues

| Loi | Densité | $F(x)$ | $E(X)$ | $V(X)$ |
|---|---|---|---|---|
| Uniforme $\mathcal U([a, b])$ | $\dfrac{1}{b - a}$ sur $[a, b]$, 0 sinon | $\dfrac{x - a}{b - a}$ sur $[a, b]$ | $\dfrac{a + b}{2}$ | $\dfrac{(b - a)^2}{12}$ :material-gift-outline: |
| Exponentielle $\mathcal E(\lambda)$ | $\lambda e^{-\lambda x}$ pour $x \ge 0$, 0 sinon | $1 - e^{-\lambda x}$ pour $x \ge 0$ | $\dfrac{1}{\lambda}$ | $\dfrac{1}{\lambda^2}$ :material-gift-outline: |
| Normale $\mathcal N(\mu, \sigma)$ | $\dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}$ :material-gift-outline: | $\Phi\left(\dfrac{x - \mu}{\sigma}\right)$ | $\mu$ | $\sigma^2$ |

**Uniforme sur une réunion d'intervalles** : densité constante $= \dfrac{1}{\text{longueur totale}}$ sur la réunion.
Exemple : sur $[-3, -1] \cup [2, 4]$, longueur $2 + 2 = 4$, donc $f = \dfrac14$.

**Exponentielle**

| | Formule |
|---|---|
| Survie | $P(X > x) = e^{-\lambda x}$ |
| Sans mémoire | $P(X > t + s \mid X > t) = P(X > s)$ |
| Minimum de deux exponentielles indépendantes | $P\big(\min(X, Y) > s\big) = e^{-\lambda s}\,e^{-\nu s} = e^{-(\lambda + \nu)s}$ |

!!! piege "Paramètre"
    Une durée **moyenne** de 5 min donne $\lambda = \dfrac15$, pas $\lambda = 5$.

**Normale**

| | Formule |
|---|---|
| Centrer-réduire | $Z = \dfrac{X - \mu}{\sigma} \sim \mathcal N(0, 1)$ (on divise par $\sigma$, pas par $\sigma^2$) |
| Fonction $\Phi$ | $\Phi(z) = P(Z \le z)$, lue dans la table :material-gift-outline: |
| Calculs | $P(X \le x) = \Phi\left(\dfrac{x - \mu}{\sigma}\right)$, $\quad P(a \le X \le b) = \Phi\left(\dfrac{b - \mu}{\sigma}\right) - \Phi\left(\dfrac{a - \mu}{\sigma}\right)$ |
| Symétrie | $\Phi(-z) = 1 - \Phi(z)$, $\quad P(Z \ge z) = 1 - \Phi(z)$, $\quad \Phi(0) = \dfrac12$ |
| Combinaison (indépendantes) | $aX + bY \sim \mathcal N\left(a\mu_1 + b\mu_2,\ \sqrt{a^2\sigma_1^2 + b^2\sigma_2^2}\right)$ |
| Binomiale → normale | $\dfrac{X_n - np}{\sqrt{np(1 - p)}} \to \mathcal N(0, 1)$ si $X_n \sim \mathcal B(n, p)$ |
| TCL | $\dfrac{\overline X_n - \mu}{\sigma / \sqrt n} \to \mathcal N(0, 1)$ |

**Retrouver $\mu$ et $\sigma$** à partir de deux pourcentages : traduire chaque pourcentage en
$\dfrac{x_i - \mu}{\sigma} = z_i$ avec la table, puis résoudre le système de 2 équations
$x_1 = \mu + z_1\sigma$, $\ x_2 = \mu + z_2\sigma$.

**Intégrales utiles**

$$
\int_0^{+\infty} \lambda e^{-\lambda x}\,dx = 1
\qquad
\int x^n\,dx = \frac{x^{n+1}}{n+1}
\qquad
\int \sin x\,dx = -\cos x
\qquad
\int u\,v' = [uv] - \int u'\,v
$$
