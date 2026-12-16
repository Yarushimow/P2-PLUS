---
title: "Fiche DE — Toutes les méthodes"
description: "Fiche DE de Fonctions de plusieurs variables : pour chaque situation des chapitres 1 à 7, la méthode à appliquer, avec schémas et arbres de décision."
---

# Fiche DE — Situation → méthode

DE du **vendredi 18 décembre**, 1 h 50. Programme : **chapitres 1 à 7**.

!!! abstract "Le principe"
    En FDPV, on ne réfléchit pas longtemps : on **reconnaît la situation**, puis on applique la méthode.
    Chaque tableau ci-dessous se lit « je vois ça → je fais ça ».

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

!!! example "Exemple type (rédaction DE)"
    Extrema de $f = xy$ sur $x^2 + y^2 = 2$.

    - Le cercle est fermé et borné, $f$ est continue : max et min existent.
    - $L = xy - \lambda(x^2 + y^2 - 2)$ : $y = 2\lambda x$ et $x = 2\lambda y$.
    - Donc $y = 4\lambda^2 y$. Si $y = 0$ alors $x = 0$, impossible sur le cercle. Donc $\lambda = \pm\frac12$, puis $y = \pm x$.
    - Avec la contrainte : $(1, 1)$, $(-1, -1)$ donnent $f = 1$ ; $(1, -1)$, $(-1, 1)$ donnent $f = -1$.
    - **Max 1** en $(1, 1)$ et $(-1, -1)$, **min −1** en $(1, -1)$ et $(-1, 1)$.

## Pour s'entraîner

[DE blanc](../annales/annale-de-blanc.md) · [DE 2024](../annales/annale-de-2024.md) · [DE 2023](../annales/annale-de-2023.md) · [TD 7 corrigé](../td/td-7-optimisation.md)
