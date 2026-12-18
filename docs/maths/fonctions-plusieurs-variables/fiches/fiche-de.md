---
title: "Fiche DE — Toutes les méthodes"
description: "Fiche DE de Fonctions de plusieurs variables : points faibles personnels, puis pour chaque situation des chapitres 1 à 7 la méthode à appliquer, avec schémas, arbres de décision et exemples rédigés."
---

# Fiche DE — Situation → méthode

DE du **vendredi 18 décembre**, 1 h 50. Programme : **chapitres 1 à 7**.

**Avant le DE** : relire d'abord [Mes points faibles](#mes-points-faibles-a-relire-en-premier), puis [Tous les cas : extrema et optimisation](#tous-les-cas-extrema-et-optimisation), [Ce qui tombe au DE](#ce-qui-tombe-au-de-analyse-des-annales-2021-2026) et [À maîtriser en plus](#a-maitriser-en-plus-pas-encore-travaille) (environ 15 points sur 20 dans les deux derniers DE).

!!! abstract "Le principe"
    En FDPV, on ne réfléchit pas longtemps : on **reconnaît la situation**, puis on applique la méthode.
    Chaque tableau ci-dessous se lit « je vois ça → je fais ça ».

## Mes points faibles (à relire en premier)

D'après les erreurs faites pendant les révisions : **les méthodes sont acquises, les points perdus viennent
des fins de calcul et des cas oubliés**. Aller toujours **jusqu'au résultat final** et **traiter chaque cas**.

### 1. Domaines et courbes de niveau

!!! piege "Erreurs faites"
    - $\ln$ au **dénominateur** : oublier $\ln(A) \neq 0$, c'est-à-dire **$A \neq 1$** (en plus de $A > 0$).
    - Sens de l'inégalité : $4 - x^2 - y^2 \geq 0 \iff x^2 + y^2 \mathbf{\leq} 4$ (intérieur), pas $\geq$.
    - Dire « ln(1) exclu » sans le **traduire en $x, y$** : $4 - x^2 - y^2 \neq 1 \iff x^2 + y^2 \neq 3$.
    - Confondre **surface** et **courbe de niveau** : $z = \sqrt{x^2 + y^2}$ est un **cône** (surface) ; ses niveaux sont des **cercles** de rayon $k$.

!!! methode "Réflexes"
    1. « = » donne la courbe frontière, un **point test** donne le côté, strict / large donne pointillés / trait plein.
    2. Ellipse : diviser par $k$ et faire descendre les coefficients, $x^2 + 4y^2 = k \iff \frac{x^2}{k} + \frac{y^2}{k/4} = 1$, demi-axes $\sqrt k$ et $\frac{\sqrt k}{2}$.
    3. Niveaux : **trois cas** selon $k$ (vide / un point / une courbe), avec la raison du vide (« une racine est toujours $\geq 0$ »).

### 2. Limites

!!! piege "Erreurs faites"
    - Conclure « la limite vaut 0 » parce que **toutes les droites** donnent 0. Les droites ne **prouvent** jamais une limite.
    - Dénominateur **non homogène** ($x^2 + y^4$) : les droites donnent 0, mais la parabole $x = y^2$ donne $\frac12$ → **pas de limite**.

!!! methode "Réflexes"
    | Situation | Je fais |
    |-----------|---------|
    | $p > q$ (limite 0 probable) | **Majoration** directe : $\frac{x^2}{x^2 + y^2} \leq 1$ donc $\lvert f\rvert \leq \lvert y\rvert \to 0$. Pas de droites |
    | $p = q$ | $y = mx$ : il reste du $m$, donc $m = 0$ et $m = 1$ donnent deux valeurs → pas de limite |
    | $x^2 + y^4$ ou $x^4 + y^2$ en bas | Parabole qui égalise : $x = y^2$ ou $y = x^2$ |
    | $x^2 + y^2$ en bloc | Poser $t = x^2 + y^2 \to 0$ : $\frac{\sin t}{t} \to 1$, $\frac{e^t - 1}{t} \to 1$, $\frac{\ln(1 + t)}{t} \to 1$, $\frac{1 - \cos t}{t^2} \to \frac12$ |
    | Continuité | Limite **puis comparer à $f(0, 0)$** |

### 3. Dérivées partielles

!!! piege "Erreurs faites"
    - Oublier la **règle du produit** : $f = x^2 e^{xy}$ donne $f_x = 2x\,e^{xy} + x^2\,y\,e^{xy}$ (les **deux** facteurs dépendent de $x$).
    - Définition au point : oublier le dénominateur. $f = \frac{x^3}{x^2 + y^2}$ : $f(h, 0) = \frac{h^3}{h^2} = h$, **puis** $\frac{h - 0}{h} = 1$.
    - Plan tangent ou EDP laissés à la formule, **sans le résultat final**.

!!! methode "Réflexes"
    - Plan tangent : calculer $f(a, b)$, $f_x(a, b)$, $f_y(a, b)$ **en nombres**, puis simplifier : $z = 4x + y - 3$.
    - EDP avec $u = x + y$, $v = x - y$ : $f_x = g_u + g_v$, $f_y = g_u - g_v$ ; remplacer, simplifier, conclure **$f(x, y) = \varphi(x + y)$** avec $\varphi$ quelconque.

### 4. Intégrales (point le plus faible)

!!! piege "Erreurs faites"
    - Ne pas savoir où trouver les **bornes de $x$** : ce sont les **abscisses des intersections** (résoudre bas = haut).
    - Oublier les bornes de $\theta$ en polaires.

!!! methode "Réflexes"
    1. Intersections : $x^2 = x + 2 \iff (x - 2)(x + 1) = 0$, donc $x \in [-1, 2]$.
    2. Qui est en bas ? Tester $x = 0$.
    3. $f$ ne dépend pas de $y$ : $\int_{\text{bas}}^{\text{haut}} f\,dy = f \times (\text{haut} - \text{bas})$.
    4. Polaires : **$r\,dr\,d\theta$**, et si tout se sépare, **produit de deux intégrales simples**.
    5. Inversion de l'ordre (rare, souvent en QCM) : dessiner, $y$ = nombres (bas et haut du domaine), $x$ = courbe de **gauche** → courbe de **droite**.

    | Zone | $\theta$ |
    |------|----------|
    | $x \geq 0$, $y \geq 0$ | $0 \to \frac\pi2$ |
    | $y \geq 0$ | $0 \to \pi$ |
    | $x \geq 0$ | $-\frac\pi2 \to \frac\pi2$ |
    | disque entier | $0 \to 2\pi$ |
    | au-dessus de $y = x$ et $y = -x$ | $\frac\pi4 \to \frac{3\pi}{4}$ |
    | $x \geq 0$ et $y \geq -x$ | $-\frac\pi4 \to \frac\pi2$ |

### 5. Extrema

!!! piege "Erreurs faites"
    - Après avoir trouvé les $x$, oublier de **calculer le $y$ correspondant** : avec $y = x^2$, $x = 0 \to (0, 0)$, $x = 1 \to (1, 1)$.

!!! methode "Réflexes"
    - Système : **isoler** une variable dans une équation, **remplacer** dans l'autre, factoriser.
    - **Point selle** = point critique qui n'est ni min ni max : ça monte dans une direction, ça descend dans l'autre ($AC - B^2 < 0$).
    - Hessienne **constante** et définie positive : $f$ convexe, le min est **global**.
    - Pas global : un chemin vers $-\infty$ ($f(x, 0) = x^3$).

### 6. Optimisation (Lagrange)

!!! piege "Erreurs faites"
    - Écrire $2\lambda x = 2\lambda y$ alors que les deux valent **des nombres différents** (2 et 1).
    - Oublier un cas : avec $y = -x$, les points sont $(1, -1)$ et $(-1, 1)$, **pas** $(1, 1)$.

!!! methode "Réflexes"
    1. **Toujours diviser** l'équation en $x$ par l'équation en $y$ : $\frac{2\lambda x}{2\lambda y} = \frac21 \Rightarrow x = 2y$.
    2. Avant de diviser, vérifier que le dénominateur n'est pas nul (sinon traiter ce cas à part).
    3. Pour **chaque cas**, recalculer le $y$ qui va avec chaque $x$.
    4. **Tableau des valeurs** : la plus grande = max, la plus petite = min (contrainte fermée bornée).

## Ce qui tombe au DE (analyse des annales 2021 → 2026)

Les DE 2024-2025 et 2025-2026 ont **exactement la même structure** : c'est le format le plus probable.

| Exercice | Points | Contenu | Annales |
|----------|:------:|---------|---------|
| 1 | 5-6 | Extrema d'un polynôme de degré 4, **avec un point où $AC - B^2 = 0$** | $x^4 + xy^2 - x^2$ (2025-26), $x^4 - 2x^2y^2 + 2y^2$ (2024-25), $x^2y^2 - x^2 - y^2$ (2021-22) |
| 2 | 3 | Matrices « hessiennes ? convexe ? » **ou** dérivées lourdes | hessiennes $3\times3$, $5\times5$ (2024-25) ; $f_{xx}$… de $e^{-(x^2 + y^2)}$ (2025-26) |
| 3 | 5-6 | Contrainte **linéaire**, « sans le Lagrangien » **puis** « avec » | $xy$ sur $y - 2x = 4$ (2024-25) ; $x^4 + y^4$ sur $x + y = 0$ puis $x + y = 1$ (2025-26) |
| 4 | 6-7 | **Intégrale triple appliquée** + limite quand un paramètre $\to\infty$ | électron en sphériques (2025-26), trompette de Torricelli en cylindriques (2024-25) |
| Bonus | 3-5 | $n$ variables ou volume « culture » | Viviani (2023-24), $\sum x_k^2 + (\sum x_k)^2 - \sum x_k$ (2025-26) |

Plus anciens (2021-2024) : vrai / faux de cours, gradient lu sur des lignes de niveau, EDP par changement de variables, limite, intégrales doubles en polaires.

## Tous les cas : extrema et optimisation

### A. Extrema libres (sans contrainte)

| Situation | Méthode | Conclusion |
|-----------|---------|------------|
| Trouver les points critiques | $f_x = 0$ et $f_y = 0$, **factoriser** ; chaque cas d'une équation **remplacé dans l'autre** | Liste des points $(a, b)$ |
| $AC - B^2 > 0$ et $A > 0$ | Hessienne au point | **Minimum local** |
| $AC - B^2 > 0$ et $A < 0$ | Hessienne au point | **Maximum local** |
| $AC - B^2 < 0$ | Hessienne au point | **Point selle** (ni min ni max) |
| $AC - B^2 = 0$ | **Regrouper** $f(a + h, b + k) - f(a, b)$ en termes de signe connu, sinon **deux chemins** | Signe constant $\geq 0$ : min ; $\leq 0$ : max ; deux signes : selle |
| 3 variables | Hessienne $3\times3$ : mineurs en coin | $+, +, +$ : min ; $-, +, -$ : max ; sinon selle |

!!! example "Montrer un point selle avec deux chemins"
    $f = x^2 - y^2$ en $(0, 0)$ : sur $y = 0$, $f = x^2 > 0$ ; sur $x = 0$, $f = -y^2 < 0$. Deux signes : **selle**.

**Le min (ou max) est-il global ?**

| Pour dire… | Méthode | Exemple |
|------------|---------|---------|
| **Oui, min global** | $f$ **convexe** (hessienne SDP **partout**) | $x^2 - 4x + y^2$ : $H = \begin{pmatrix} 2 & 0 \\ 0 & 2\end{pmatrix}$ → min global $-4$ en $(2, 0)$ |
| **Oui, min global** | Écrire $f - f(a, b)$ comme une **somme de carrés** | $x^2 - 4x + y^2 = (x - 2)^2 + y^2 - 4 \geq -4$ |
| **Oui, max global** | $f$ **concave** (hessienne SDN partout) ou $f(a, b) - f$ = somme de carrés | $4(x^2 + y^2) - (x^2 + y^2)^2 = 4 - (x^2 + y^2 - 2)^2 \leq 4$ |
| **Non** | Un **chemin** où $f \to -\infty$ (pour un min) ou $+\infty$ (pour un max), ou un point avec une valeur plus petite / plus grande | $x^3 + y^3 - 3xy$ : $f(x, 0) = x^3 \to -\infty$, le min local $-1$ n'est pas global |

### B. Extrema sous contrainte $g(x, y) = 0$

**Étape 1 — trouver les candidats** (deux méthodes, souvent les deux demandées) :

| Méthode | Quand | Comment |
|---------|-------|---------|
| **Sans Lagrangien** (substitution) | On peut isoler $y$ (ou $x$) : droite $y = ax + b$, $y = x^2$… | $h(x) = f(x, y(x))$, puis $h'(x) = 0$ |
| **Lagrangien** | Toujours possible ; obligatoire si on ne peut pas isoler (cercle, ellipse) | $L = f - \lambda g$ ; $f_x = \lambda g_x$, $f_y = \lambda g_y$, $g = 0$ |

!!! methode "Éliminer $\lambda$ (Lagrangien)"
    1. **Diviser** l'équation en $x$ par l'équation en $y$ : les $\lambda$ disparaissent.
    2. Avant de diviser : traiter **à part** les cas où un dénominateur est nul ($x = 0$, $y = 0$, $\lambda = 0$) et vérifier s'ils respectent la contrainte.
    3. Relation obtenue ($x = y$, $x = 2y$, $y = \pm x$…) → la remplacer dans **la contrainte**.
    4. Pour **chaque cas**, recalculer le $y$ qui va avec chaque $x$.

**Étape 2 — classer** (c'est là que la nature de la contrainte compte) :

| Contrainte | Méthode | Conclusion |
|------------|---------|------------|
| **Bornée** (cercle, ellipse, sphère) | $f$ continue sur un fermé borné : **tableau des valeurs** aux candidats | Plus grande = **max global**, plus petite = **min global** |
| **Non bornée** (droite) | **Substitution** : signe de $h''$ au point | $h'' > 0$ : **min** ; $h'' < 0$ : **max** |
| Non bornée, $h'' = 0$ au point | Signe de $h(x) - h(x_0)$ | $\geq 0$ : min ; $\leq 0$ : max ; change : aucun des deux |
| **Global** sur une droite ? | $h$ convexe ($h'' \geq 0$ partout) → min global ; $h \to \pm\infty$ → pas de max / pas de min | « Pas de maximum car $h \to +\infty$ » |

!!! example "Cercle : $f = xy$ sur $x^2 + y^2 = 2$"
    $y = 2\lambda x$, $x = 2\lambda y$. On divise : $\frac yx = \frac xy$, donc $x^2 = y^2$, $y = \pm x$ ($y = 0$ donne $x = 0$, hors du cercle).
    $y = x$ : $(1, 1)$, $(-1, -1)$, $f = 1$. $y = -x$ : $(1, -1)$, $(-1, 1)$, $f = -1$.
    Cercle borné : **max 1**, **min −1** (globaux).

!!! example "Droite : $f = xy$ sur $y - 2x = 4$ (DE 2024-25)"
    Sans : $h(x) = x(2x + 4) = 2x^2 + 4x$, $h' = 0$ en $x = -1$, $h'' = 4 > 0$ : **min $-2$** en $(-1, 2)$ ; $h \to +\infty$ : **pas de max**.
    Avec : $y + 2\lambda = 0$, $x - \lambda = 0$ → $y = -2x$ → même point ; nature reprise de la substitution.

### C. Domaine plein (disque, carré, triangle)

1. **Intérieur** : $\nabla f = 0$, garder les points **strictement dedans**.
2. **Chaque bord** : segment → substitution ; cercle → Lagrange, ou remplacer $x^2 + y^2$ par $R^2$, ou $x = R\cos t$, $y = R\sin t$.
3. **Coins**.
4. **Tableau** : max global et min global (fermé borné).

### Signe d'une matrice $2\times2$ : SDP, SDN, définie, indéfinie

$H = \begin{pmatrix} A & B \\ B & C\end{pmatrix}$, $\det H = AC - B^2$. **Aucune condition sur $B$ seul** : $B$ n'intervient que dans le déterminant.

| Nature | Conditions | Lien extrema / convexité |
|--------|------------|--------------------------|
| **Définie positive** | $A > 0$ et $\det > 0$ (alors $C > 0$ aussi) | Point critique : **minimum local** |
| **Définie négative** | $A < 0$ et $\det > 0$ (alors $C < 0$ aussi) | **Maximum local** |
| **Indéfinie** | $\det < 0$ (ou $A$ et $C$ de signes opposés) | **Point selle** ; $f$ ni convexe ni concave |
| **SDP** (semi-définie positive) | $A \geq 0$ **et** $C \geq 0$ **et** $\det \geq 0$ (les trois) | Partout : $f$ **convexe** |
| **SDN** (semi-définie négative) | $A \leq 0$ **et** $C \leq 0$ **et** $\det \geq 0$ | Partout : $f$ **concave** |

!!! example "Exemples"
    - $\begin{pmatrix} 2 & 1 \\ 1 & 2\end{pmatrix}$ : $A = 2 > 0$, $\det = 3 > 0$ → définie positive.
    - $\begin{pmatrix} 1 & 2 \\ 2 & 1\end{pmatrix}$ : $\det = -3 < 0$ → indéfinie.
    - $\begin{pmatrix} 1 & 1 \\ 1 & 1\end{pmatrix}$ : $A = C = 1 \geq 0$, $\det = 0$ → **SDP** (pas définie).
    - $\begin{pmatrix} 0 & 0 \\ 0 & 1\end{pmatrix}$ : $0, 1, \det = 0$ → **SDP**.
    - $\begin{pmatrix} 0 & 0 \\ 0 & -1\end{pmatrix}$ : $A = 0$, $C = -1$, $\det = 0$ → **SDN** (piège : $A = 0$ et $\det = 0$ ne suffisent pas, il faut regarder $C$).
    - $\begin{pmatrix} 0 & 1 \\ 1 & 1\end{pmatrix}$ : $\det = -1 < 0$ → indéfinie.

!!! methode "$3\times3$"
    - Définie positive : mineurs en coin $\Delta_1 > 0$, $\Delta_2 > 0$, $\Delta_3 > 0$.
    - Définie négative : $\Delta_1 < 0$, $\Delta_2 > 0$, $\Delta_3 < 0$.
    - SDP : **tous** les mineurs principaux $\geq 0$ (les 3 termes diagonaux, les 3 déterminants $2\times2$ diagonaux, le $\det$). SDN : diagonaux $\leq 0$, $2\times2$ $\geq 0$, $\det \leq 0$.

### D. Convexité

| Question | Méthode |
|----------|---------|
| $f$ convexe sur $\mathbb{R}^2$ ? | $H$ SDP **pour tout** $(x, y)$ : $A \geq 0$, $C \geq 0$, $AC - B^2 \geq 0$ |
| $f$ concave ? | $H$ SDN partout : $A \leq 0$, $C \leq 0$, $AC - B^2 \geq 0$ |
| Ni l'un ni l'autre | Trouver **un** point où $H$ est indéfinie ($AC - B^2 < 0$), ou deux points de signes opposés |
| Domaine de convexité | Résoudre les inégalités SDP en $x, y$ : $H = \begin{pmatrix} 2 + 6x & 0 \\ 0 & 2\end{pmatrix}$ → $x \geq -\frac13$ |
| Matrice hessienne possible ? | **Symétrique** obligatoire ; 0 sur la diagonale avec un terme non nul sur sa ligne → indéfinie |

## À maîtriser en plus (pas encore travaillé)

### 1. Extrema quand $AC - B^2 = 0$ (chaque année)

!!! methode "Méthode"
    Le test ne conclut pas : on étudie le **signe de $f(a + h, b + k) - f(a, b)$** près du point.

    1. Essayer les **axes** : $f(x, 0)$, $f(0, y)$.
    2. Essayer une **courbe** qui annule un terme gênant ($y = x$, $y = -x$, $x = y^2$…).
    3. **Deux signes différents** → point selle. **Signe constant** (par exemple une somme de carrés) → extremum.

!!! example "DE 2024-25 : $f = x^4 - 2x^2y^2 + 2y^2$ (rédigé pas à pas)"
    **Étape 1 — Dérivées, factorisées.**
    $f_x = 4x^3 - 4xy^2 = 4x(x^2 - y^2)$ et $f_y = -4x^2y + 4y = 4y(1 - x^2)$.

    **Étape 2 — Points critiques : chaque cas de $f_y = 0$, remplacé dans $f_x = 0$.**
    Un point critique annule $f_x$ **et** $f_y$ en même temps.

    - Cas $y = 0$ : $f_x = 4x^3 = 0$ donc $x = 0$ → $(0, 0)$.
    - Cas $x = \pm1$ : $f_x = 4x(x^2 - y^2) = 0$ avec $x \neq 0$, donc $y^2 = x^2 = 1$, $y = \pm1$ → $(1, 1)$, $(1, -1)$, $(-1, 1)$, $(-1, -1)$.

    **Erreur à ne pas faire** : écrire $(1, 0)$ parce que $x = 1$ annule $f_y$. Vérification : $f_x(1, 0) = 4 \neq 0$, ce n'est **pas** un point critique.

    **Étape 3 — Hessienne.** $A = 12x^2 - 4y^2$, $B = -8xy$, $C = 4 - 4x^2$.

    - $(\pm1, \pm1)$ : $A = 8$, $B = \mp8$, $C = 0$, $AC - B^2 = -64 < 0$ → **4 points selle**.
    - $(0, 0)$ : $A = 0$, $B = 0$, $C = 4$, $AC - B^2 = 0$ → **le test ne conclut pas**.

    **Étape 4 — Cas $AC - B^2 = 0$ : regrouper $f$ pour voir son signe.**
    $f = x^4 + 2y^2(1 - x^2)$. Près de $(0, 0)$, $\lvert x\rvert < 1$ donc $1 - x^2 > 0$ : les deux termes sont $\geq 0$, donc $f(x, y) \geq 0 = f(0, 0)$.
    **Minimum local** en $(0, 0)$.

    Si on n'arrive pas à regrouper : tester deux chemins ; deux signes différents → selle.

!!! example "DE 2025-26 : $f = x^4 + xy^2 - x^2$"
    - $f_y = 2xy = 0$ : $x = 0$ **ou** $y = 0$. $x = 0$ donne $y = 0$ ; $y = 0$ donne $4x^3 - 2x = 0$, $x \in \{0, \pm\frac{1}{\sqrt2}\}$.
    - $A = 12x^2 - 2$, $B = 2y$, $C = 2x$.
    - $\big(\frac{1}{\sqrt2}, 0\big)$ : $A = 4$, $C = \sqrt2$, $\det > 0$ : **min local**, $f = -\frac14$. $\big(-\frac{1}{\sqrt2}, 0\big)$ : $C = -\sqrt2$, $\det < 0$ : **selle**.
    - $(0, 0)$ : $A = -2$, $B = C = 0$, $\det = 0$. Sur $y = 0$ : $x^4 - x^2 < 0$ près de 0. Sur $x = y^2$ : $y^8 > 0$. **Selle.**

### 2. Contrainte linéaire : sans puis avec Lagrangien (chaque année)

!!! piege "Une droite n'est pas bornée"
    On ne peut **pas** « comparer les valeurs » comme sur un cercle. On classe **avec la substitution** : étude de $g(x) = f(x, y(x))$, signe de $g''$ ou de $g(x) - g(x_0)$.

!!! example "DE 2024-25 : $f = xy$ sur $y - 2x = 4$"
    - **Sans** : $y = 2x + 4$, $g(x) = 2x^2 + 4x$, $g' = 4x + 4 = 0$, $x = -1$, $y = 2$. $g'' = 4 > 0$ : **minimum $-2$** en $(-1, 2)$, pas de maximum.
    - **Avec** : $L = xy - \lambda(y - 2x - 4)$. $L_x = y + 2\lambda = 0$, $L_y = x - \lambda = 0$ : $y = -2x$, puis $-4x = 4$ : même point $(-1, 2)$. Nature : celle trouvée par substitution.

!!! example "DE 2025-26 : $f = x^4 + y^4$ sur $x + y = 1$ (rédigé pas à pas)"
    **Sans Lagrangien (substitution).**

    1. On isole : $y = 1 - x$. On remplace : $g(x) = f(x, 1 - x) = x^4 + (1 - x)^4$.
    2. $g'(x) = 4x^3 - 4(1 - x)^3$ (dérivée de $(1 - x)^4$ : $4(1 - x)^3 \times (-1)$).
    3. $g'(x) = 0 \iff x^3 = (1 - x)^3 \iff x = 1 - x \iff x = \frac12$ (la fonction cube est bijective). Donc $y = \frac12$.
    4. $g''(x) = 12x^2 + 12(1 - x)^2 > 0$ partout : $g$ est **convexe**, donc **minimum global** en $\big(\frac12, \frac12\big)$, de valeur $f = \frac1{16} + \frac1{16} = \frac18$. **Pas de maximum** ($g \to +\infty$).

    **Avec le Lagrangien.**

    1. $L = x^4 + y^4 - \lambda(x + y - 1)$.
    2. $L_x = 4x^3 - \lambda = 0$, $L_y = 4y^3 - \lambda = 0$, $x + y = 1$.
    3. On élimine $\lambda$ : $4x^3 = \lambda = 4y^3$, donc $x^3 = y^3$, donc $x = y$.
    4. Contrainte : $2x = 1$, $x = y = \frac12$. **Même point.**
    5. La droite n'est **pas bornée** : on ne compare pas des valeurs, on reprend la nature trouvée par substitution (**minimum global $\frac18$**).

    **Même chose sur $x + y = 0$** : $g = x^4 + x^4 = 2x^4$, $g' = 8x^3 = 0$ en $x = 0$. Ici $g''(0) = 0$ ne conclut pas, mais $g(x) = 2x^4 \geq 0 = g(0)$ : **minimum global 0** en $(0, 0)$.

### 3. Intégrales triples appliquées (6-7 points)

!!! methode "Sphériques"
    $x = r\sin\varphi\cos\theta$, $y = r\sin\varphi\sin\theta$, $z = r\cos\varphi$, **$dx\,dy\,dz = r^2\sin\varphi\,dr\,d\varphi\,d\theta$**,
    $\theta \in [0, 2\pi]$, $\varphi \in [0, \pi]$. Si $f$ ne dépend que de $r$ : $\iiint = 4\pi\int r^2 f(r)\,dr$.

!!! example "DE 2025-26 : électron"
    $\psi^2 = \frac{e^{-2r/a}}{\pi a^3}$ sur la boule de rayon $K$ :
    $P_K = \frac{4}{a^3}\int_0^K r^2 e^{-2r/a}\,dr$ (**intégration par parties deux fois**).
    $\int_0^{+\infty} r^2 e^{-cr}\,dr = \frac{2}{c^3}$, avec $c = \frac2a$ : $\frac{a^3}{4}$. Donc **$P_K \to 1$** : l'électron est forcément quelque part dans l'espace.

!!! methode "Intégration par parties"
    $\int u v' = [uv] - \int u' v$. Avec $u = r^2$ puis $u = r$ et $v' = e^{-cr}$ :
    $\int r^2 e^{-cr}\,dr = -e^{-cr}\Big(\frac{r^2}{c} + \frac{2r}{c^2} + \frac{2}{c^3}\Big)$.

!!! example "DE 2024-25 : Torricelli (cylindriques)"
    Rayon $\frac1z$ pour $z \in [1, M]$ : $V(M) = \int_1^M \pi\frac{1}{z^2}\,dz = \pi\big(1 - \frac1M\big) \to \pi$ (volume fini).
    Aire : $P(z) = \frac{2\pi}{z}$, $A(M) = 2\pi\ln M \to +\infty$ (aire infinie). Paradoxe : on remplit la trompette avec une quantité finie de peinture, mais on ne peut pas la peindre.

!!! tip "Symétrie (2021, 2022, 2023)"
    $xyz$, $\frac{xyz}{x^2 + y^2 + z^2}$, $xyz^2$ sur une boule ou une demi-boule symétrique : intégrande **impaire** en une variable dont le domaine est symétrique → **0**, sans calcul.

### 4. « Ces matrices peuvent-elles être des hessiennes ? »

!!! methode "Méthode (DE 2024-25)"
    1. **Symétrique ?** Sinon : pas une hessienne (Schwarz). Exemple : la $5\times5$ du DE 2024-25 a $155$ en position $(1, 4)$ et $15$ en $(4, 1)$.
    2. Un **0 sur la diagonale** avec un terme non nul sur sa ligne : le mineur $\begin{vmatrix} 0 & b \\ b & c\end{vmatrix} = -b^2 < 0$ → **indéfinie**, ni convexe ni concave.
    3. $\begin{pmatrix} 0 & 0 \\ 0 & 1\end{pmatrix}$ : mineurs $0$, $1$, $0$ tous $\geq 0$ → SDP → **convexe** (pas concave).
    4. « Domaine où $f$ est convexe » : $f = x^2 + y^2 + x^3$, $H = \begin{pmatrix} 2 + 6x & 0 \\ 0 & 2\end{pmatrix}$ SDP $\iff x \geq -\frac13$.

### 5. Vrai / faux et cours

| Affirmation | Réponse |
|-------------|---------|
| Dérivées partielles en un point ⇒ continue | **Faux** ($\frac{2xy}{x^2 + y^2}$) |
| Continue ⇒ dérivées partielles | **Faux** ($\lvert x\rvert$) |
| Dérivées partielles ⇒ différentiable | **Faux** ; il faut $C^1$ |
| Convexe ⇒ admet un minimum | **Faux** ($e^x$) |
| Extremum local (intérieur, $f$ différentiable) ⇒ point critique | **Vrai** ; la réciproque est fausse (point selle) |
| Schwarz | $f$ de classe $C^2$ ⇒ $f_{xy} = f_{yx}$ |
| Minimum local en $A$ | Il existe une boule $B$ autour de $A$ telle que $f(M) \geq f(A)$ pour tout $M \in B$ |

### 6. Gradient sur un dessin de lignes de niveau

- $\nabla f$ est **perpendiculaire** à la ligne de niveau et pointe vers les valeurs **croissantes**.
- Signe des composantes : $f$ augmente vers la droite → $f_x > 0$ ; vers le haut → $f_y > 0$.
- Descente la plus raide : **$-\nabla f$**. Skis à l'horizontale : le long de la ligne de niveau, $\perp \nabla f$.
- Points critiques sur un dessin : centres de cercles concentriques (extremum), croisement de lignes (selle).

## Chapitre 1 — Domaines et courbes de niveau

| Je vois… | Je fais… |
|----------|----------|
| Dénominateur | $\neq 0$ |
| Racine | $\geq 0$ |
| $\ln(A)$ | $A > 0$ |
| $\frac{1}{\sqrt{A}}$ | $A > 0$ **strict** (racine et dénominateur) |
| Une condition à dessiner | La réécrire en courbe connue (droite, cercle, parabole, ellipse) puis **tester un point** pour savoir de quel côté on est |
| « Courbes de niveau » | Résoudre $f(x, y) = k$, reconnaître la courbe, **discuter selon $k$** (courbe / un point / vide) |
| $9 - x^2 - 9y^2 > 0$ | Diviser pour avoir $\frac{x^2}{9} + y^2 < 1$ : intérieur d'ellipse |

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/domaine.svg"

!!! piege "Bords"
    $\geq$ : bord inclus (trait plein). $>$ ou $\neq$ : bord exclu (pointillés). Le point test ne doit pas être **sur** la courbe.

## Chapitre 2 — Limites et continuité

| Je vois… | Je fais… |
|----------|----------|
| Limite en un point | **Remplacer**. Un nombre : fini. $\frac{c}{0}$ ($c \neq 0$) : pas de limite finie. $\frac00$ : suite |
| Point $\neq (0, 0)$ | Recentrer : $X = x - a$, $Y = y - b$ |
| Je pense « pas de limite » | **Deux chemins, deux valeurs** : $y = mx$ (il reste du $m$ → $m = 0$ et $m = 1$), puis $y = x^2$ ou $x = y^2$ |
| Toutes les droites donnent pareil | Tester la **parabole** qui équilibre le dénominateur ($x^4 + y^2$ → $y = x^2$) |
| Je pense « la limite vaut $\ell$ » | **Prouver** : majoration $\lvert f - \ell\rvert \leq g \to 0$, ou **polaires** ($r \times$ terme borné en $\theta$) |
| Degrés haut $p$ / bas $q$ | $p > q$ : limite 0 probable. $p = q$ : pas de limite probable |
| Continuité d'une fonction en deux morceaux | Ailleurs : opérations sur fonctions continues. Au point : limite, puis **comparer à $f(a)$** |

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/limite.svg"

!!! tip "Majorations à connaître"
    $\frac{x^2}{x^2 + y^2} \leq 1$, $\quad \lvert x\rvert \leq \sqrt{x^2 + y^2}$, $\quad 2\lvert xy\rvert \leq x^2 + y^2$, $\quad \frac{\sin t}{t} \to 1$.

## Chapitre 3 — Dérivées partielles

| Je vois… | Je fais… |
|----------|----------|
| $f_x$ | Dériver en $x$, **$y$ constante** |
| Dérivée au point problématique (fonction en deux morceaux) | **Définition** : $f_x(0, 0) = \lim\limits_{h\to0}\frac{f(h, 0) - f(0, 0)}{h}$ |
| « $f$ est-elle $C^1$ / différentiable ? » | $f_x$, $f_y$ hors du point + au point (définition) + **limite de $f_x$, $f_y$** au point = valeurs au point ? Oui : $C^1$ ⇒ différentiable |
| $f_{xy}$ et $f_{yx}$ | Schwarz : égales si dérivées secondes continues |
| Plan tangent en $(a, b)$ | $z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$ |
| Dérivée directionnelle selon $\vec v$ | **Normer** $\vec u = \frac{\vec v}{\lVert\vec v\rVert}$, puis $\nabla f \cdot \vec u$ |
| $g(t) = f(x(t), y(t))$ | Chaîne : $g' = f_x\,x' + f_y\,y'$ |
| EDP simple ($f_x = \dots$) | Primitiver : la constante devient une **fonction de l'autre variable** |
| EDP + changement de variables imposé ($u = x + y$, $v = x - y$) | $f(x, y) = g(u, v)$, $f_x = g_u u_x + g_v v_x$, $f_y = g_u u_y + g_v v_y$, remplacer, intégrer |
| $f_{xy} = 0$ | $f = G(x) + H(y)$ |

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/gradient.svg"

## Chapitre 4 — Intégrales multiples

```mermaid
graph TD
  A[Intégrale double] --> B{Forme du domaine ?}
  B -->|Rectangle| C[Fubini, ordre au choix. f = g de x fois h de y : produit]
  B -->|Entre deux courbes| D[Dessiner, intersections, tranches verticales]
  B -->|Disque, couronne, secteur, ou x²+y² dans f| E[Polaires : r dr dθ]
  B -->|Ellipse| F[x = a r cos θ, y = b r sin θ : ab r dr dθ]
  B -->|Changement u, v imposé| G[Jacobien et transformer chaque bord]
  D --> H{Primitive impossible ?}
  H -->|Oui| I[Inverser l'ordre : tranches horizontales]
```

| Je vois… | Je fais… |
|----------|----------|
| Domaine entre deux courbes | Dessiner, intersections → $a, b$ ; tester un $x$ pour savoir qui est **en bas** ; $\int_a^b\int_{\text{bas}(x)}^{\text{haut}(x)} f\,dy\,dx$ |
| La courbe du bas ou du haut change | **Couper** le domaine en deux |
| $e^{y^2}$, $\sin(x^2)$, $\frac{\sin y}{y}$… | **Inverser l'ordre** : redessiner, relire en tranches horizontales |
| Disque, couronne, secteur, $x^2 + y^2$ | Polaires, $dx\,dy = r\,dr\,d\theta$ |
| Changement $(u, v)$ donné | $\lvert J\rvert = \left\lvert\begin{smallmatrix} x_u & x_v \\ y_u & y_v\end{smallmatrix}\right\rvert$, ou $\lvert J\rvert = 1 / \left\lvert\begin{smallmatrix} u_x & u_y \\ v_x & v_y\end{smallmatrix}\right\rvert$ si on a $u, v$ en fonction de $x, y$ |
| Domaine symétrique, $f$ impaire | Intégrale **nulle**, sans calcul |
| « Aire de $D$ » | $\iint_D 1\,dx\,dy$ |
| « Volume sous $z = f$ » | $\iint_D f\,dx\,dy$ |
| Triple, bornes en $z$ données | $\iint_D\Big(\int_{z_{\text{bas}}}^{z_{\text{haut}}} f\,dz\Big)dx\,dy$ |
| Cylindre, $x^2 + y^2$ | Cylindriques : $r\,dr\,d\theta\,dz$ |
| Boule, sphère | Sphériques : $r^2\sin\varphi\,dr\,d\varphi\,d\theta$, $\varphi \in [0, \pi]$ |

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/fubini.svg"

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/polaires.svg"

### Inverser l'ordre d'intégration (pas à pas)

**Quand ?** Quand la primitive est impossible dans l'ordre donné ($e^{y^2}$, $\sin(x^2)$, $\frac{\sin y}{y}$…), ou dans un QCM « cette intégrale est égale à… ».

**L'idée.** Le domaine ne change pas, on le **découpe autrement** :

- ordre $dy\,dx$ : **tranches verticales** (on fixe $x$, $y$ va de la courbe du **bas** à celle du **haut**) ;
- ordre $dx\,dy$ : **tranches horizontales** (on fixe $y$, $x$ va de la courbe de **gauche** à celle de **droite**).

!!! methode "Méthode en 4 étapes"
    1. **Lire** le domaine dans les bornes de départ (extérieure : nombres ; intérieure : fonctions).
    2. **Dessiner** le domaine : tracer les courbes des bornes, hachurer la zone.
    3. **Bornes extérieures (nombres)** : le $y$ le plus bas et le $y$ le plus haut du domaine.
    4. **Bornes intérieures (fonctions de $y$)** : sur une horizontale à hauteur $y$, $x$ va du bord **gauche** au bord **droit**. Écrire chaque bord sous la forme **$x = \dots(y)$** ($y = x \to x = y$ ; $y = x^2 \to x = \pm\sqrt y$).

!!! example "Exemple 1 : $\int_0^1\int_x^1 e^{y^2}\,dy\,dx$"
    1. Lecture : $0 \leq x \leq 1$ et $x \leq y \leq 1$ (au-dessus de $y = x$, en dessous de $y = 1$).
    2. Dessin : **triangle** de sommets $(0, 0)$, $(0, 1)$, $(1, 1)$.

        ```
        y
        1 ┤■■■■■■■■■
          │■■■■■■■  /
          │■■■■■  /
          │■■■  /   y = x
          │■  /
        0 └/──────────┤ x
          0          1
        ```

    3. $y$ va de **0** (sommet du bas) à **1** (côté du haut).
    4. À hauteur $y$ : à gauche l'axe **$x = 0$**, à droite la droite $y = x$, c'est-à-dire **$x = y$**.

    $$\int_0^1\int_x^1 e^{y^2}\,dy\,dx = \int_0^1\int_0^{y} e^{y^2}\,dx\,dy = \int_0^1 y\,e^{y^2}\,dy = \Big[\frac{e^{y^2}}{2}\Big]_0^1 = \frac{e - 1}{2}$$

    L'intégrale en $x$ de $e^{y^2}$ (constante en $x$) fait apparaître le facteur $y$ qui rend la primitive possible.

!!! example "Exemple 2 (QCM DE 2023-24) : $\int_{-2}^{2}\int_{x^2}^{4} f\,dy\,dx$"
    1. Lecture : $-2 \leq x \leq 2$ et $x^2 \leq y \leq 4$ : entre la parabole (en bas) et la droite $y = 4$ (en haut).
    2. Dessin : la « coupe » de la parabole, fermée en haut par $y = 4$.
    3. $y$ va de **0** (sommet de la parabole) à **4**.
    4. À hauteur $y$ : $y = x^2 \iff x = \pm\sqrt y$. Gauche : **$-\sqrt y$**, droite : **$\sqrt y$**.

    $$\int_{-2}^{2}\int_{x^2}^{4} f\,dy\,dx = \int_0^4\int_{-\sqrt y}^{\sqrt y} f\,dx\,dy \quad \text{(réponse b)}$$

!!! piege "Pièges du QCM"
    - Des bornes extérieures qui contiennent une variable ($\int_{x^2}^{4}$ dehors) : **toujours faux**.
    - Garder les mêmes bornes en échangeant seulement $dx$ et $dy$ : faux, sauf pour un **rectangle**.

!!! piege "Les trois erreurs qui coûtent des points"
    1. Oublier le **$r$** (ou le jacobien).
    2. Mettre des bornes variables à l'intégrale **extérieure**.
    3. Inverser bas et haut : toujours **tester un $x$** entre $a$ et $b$.

## Chapitre 5 — Convexité

| Je vois… | Je fais… |
|----------|----------|
| Matrice $2 \times 2$ $\begin{pmatrix} a & b \\ b & c\end{pmatrix}$ | $a > 0$, $\det > 0$ : définie positive. $a < 0$, $\det > 0$ : définie négative. $\det < 0$ : indéfinie |
| SDP ($2 \times 2$) | $a \geq 0$, **$c \geq 0$**, $\det \geq 0$ |
| Matrice $3 \times 3$, définie positive / négative | Mineurs en coin : $+, +, +$ / $-, +, -$ |
| Matrice $3 \times 3$, SDP / SDN | **Tous** les mineurs principaux (3 diagonaux, 3 déterminants $2\times2$, le $\det$) |
| Deux termes diagonaux de signes opposés | Indéfinie tout de suite |
| « $f$ est-elle convexe ? » | Hessienne **SDP partout** (concave : SDN partout) |
| Inégalité à démontrer | Trouver la fonction convexe/concave cachée ($\ln$, $e^x$, $x\ln x$), puis **Jensen** ou **tangente** |
| Domaine non convexe ($x + y \neq 0$) | Étudier chaque morceau convexe séparément |

## Chapitre 6 — Extrema libres

| Je vois… | Je fais… |
|----------|----------|
| « Points critiques » | $f_x = 0$, $f_y = 0$ en **factorisant** (jamais diviser par $x$) |
| Classer | $A = f_{xx}$, $B = f_{xy}$, $C = f_{yy}$ au point, puis $AC - B^2$ |
| $AC - B^2 = 0$ | Signe de $f(a + h, b + k) - f(a, b)$ sur des chemins : signe constant → extremum, change → selle |
| 3 variables | Hessienne : définie positive → min, définie négative → max, sinon selle |
| « Global ? » | Convexe : min global. Pour dire **non** : un chemin où $f \to \pm\infty$ |
| Problème concret (boîte, somme fixée) | Variables, fonction, contrainte pour éliminer une variable, points critiques |

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/extrema.svg"

## Chapitre 7 — Optimisation

```mermaid
graph TD
  A[Max ou min de f] --> B{Sur quoi ?}
  B -->|Tout le plan| C[Chapitre 6 : nabla f = 0 et hessienne]
  B -->|Contrainte où on isole une variable| D[Substitution : fonction d'une variable]
  B -->|Contrainte ronde : cercle, sphère| E[Lagrange puis comparer les valeurs]
  B -->|Domaine plein : disque, carré, triangle| F[Intérieur + chaque bord + coins, puis tableau]
  B -->|f affine, contraintes linéaires| G[Valeurs aux sommets du polygone]
```

| Je vois… | Je fais… |
|----------|----------|
| Contrainte $y = \dots$ (ou facile à isoler) | **Substitution** → une variable |
| Contrainte $g(x, y) = 0$ « ronde » | **Lagrange** : $L = f - \lambda g$, résoudre $f_x = \lambda g_x$, $f_y = \lambda g_y$, $g = 0$ |
| Éliminer $\lambda$ | Diviser ou combiner les équations ; ne pas oublier les cas $x = 0$, $y = 0$, $\lambda = 0$ |
| Plusieurs contraintes | Un $\lambda_i$ par contrainte : $L = f - \lambda_1 g_1 - \lambda_2 g_2$ |
| Contrainte fermée bornée (cercle, sphère) | **Comparer les valeurs** de $f$ aux candidats : la plus grande = max, la plus petite = min |
| Contrainte non bornée | Étudier $f$ autour du point en restant sur la contrainte |
| Domaine plein fermé borné | 1. $\nabla f = 0$ **à l'intérieur**. 2. **Chaque bord** (segment : substitution ; cercle : Lagrange ou $x = R\cos t$, $y = R\sin t$). 3. **Coins**. 4. Tableau des valeurs |
| Inégalités ($0 \leq x \leq 1$) | Comme un domaine plein (intérieur + bords), ou poser $x = u^2$ pour se ramener à Lagrange |
| $f$ affine + contraintes linéaires (polytope) | Calculer $f$ aux **sommets** : max et min y sont atteints |
| « Justifier l'existence » | $f$ **continue** sur un **compact** (fermé + borné) : atteint max et min (Weierstrass) |
| $f$ convexe sur un compact convexe | Le **max** est sur le **bord** |

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/lagrange.svg"

--8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/compact.svg"

!!! example "Substitution"
    $f = xy$ avec $x + y = 4$ : $y = 4 - x$, $f = 4x - x^2$, $f' = 4 - 2x = 0$, $x = y = 2$. Parabole vers le bas : **max 4**.

!!! example "Lagrange, valeurs différentes"
    $f = 2x + y$ sur $x^2 + y^2 = 5$.

    - $2 = 2\lambda x$ et $1 = 2\lambda y$. On divise : $\frac xy = 2$, donc $x = 2y$.
    - $4y^2 + y^2 = 5$ : $y = \pm1$. Candidats $(2, 1)$ et $(-2, -1)$.
    - $f(2, 1) = 5$ : **max** ; $f(-2, -1) = -5$ : **min**.

!!! example "Domaine plein : le disque"
    $f = x^2 + y^2 - 2x$ sur $x^2 + y^2 \leq 4$.

    - **Intérieur** : $f_x = 2x - 2 = 0$, $f_y = 2y = 0$ : $(1, 0)$, bien à l'intérieur ($1 < 4$). $f(1, 0) = -1$.
    - **Bord** $x^2 + y^2 = 4$ : on **remplace** $x^2 + y^2$ par 4, $f = 4 - 2x$ avec $x \in [-2, 2]$.
      Décroissante : $x = 2$ donne $f(2, 0) = 0$, $x = -2$ donne $f(-2, 0) = 8$.
    - **Tableau** : $-1$, $0$, $8$. **Min $-1$ en $(1, 0)$**, **max $8$ en $(-2, 0)$**.

    Astuce : sur un bord en cercle, si $f$ contient $x^2 + y^2$, on le remplace directement par $R^2$.

!!! example "Domaine plein : le carré"
    $f = x^2 - 2x + y^2 - 2y$ sur $[0, 3]^2$.

    | Candidat | Où | $f$ |
    |----------|----|-----|
    | $(1, 1)$ | intérieur ($\nabla f = 0$) | $-2$ |
    | $(0, 1)$, $(1, 0)$ | bords $x = 0$, $y = 0$ | $-1$ |
    | $(3, 1)$, $(1, 3)$ | bords $x = 3$, $y = 3$ | $2$ |
    | $(0, 0)$, $(3, 0)$, $(0, 3)$, $(3, 3)$ | coins | $0$, $3$, $3$, $6$ |

    **Min $-2$ en $(1, 1)$**, **max $6$ en $(3, 3)$**.

!!! example "Exemple type (rédaction DE)"
    Extrema de $f = xy$ sur $x^2 + y^2 = 2$.

    - Le cercle est fermé et borné, $f$ est continue : max et min existent.
    - $L = xy - \lambda(x^2 + y^2 - 2)$ : $y = 2\lambda x$ et $x = 2\lambda y$.
    - Donc $y = 4\lambda^2 y$. Si $y = 0$ alors $x = 0$, impossible sur le cercle. Donc $\lambda = \pm\frac12$, puis $y = \pm x$.
    - Avec la contrainte : $(1, 1)$, $(-1, -1)$ donnent $f = 1$ ; $(1, -1)$, $(-1, 1)$ donnent $f = -1$.
    - **Max 1** en $(1, 1)$ et $(-1, -1)$, **min −1** en $(1, -1)$ et $(-1, 1)$.

## Pour s'entraîner

[DE blanc](../annales/annale-de-blanc.md) · [DE 2024](../annales/annale-de-2024.md) · [DE 2023](../annales/annale-de-2023.md) · [TD 7 corrigé](../td/td-7-optimisation.md)
