---
title: "Fiche DE — Révision complète"
description: "Fiche de révision du DE de SP301 : chapitres 1 et 2, théorème de Gauss en détail (symétries, méthode, cas types), rappels Biot-Savart et Ampère, questions de cours et pièges."
---

# Fiche DE — Révision complète

!!! abstract "Mode d'emploi"
    DE le **vendredi 18 décembre, 13h50 – 15h40** : 5 exercices et quelques questions de cours,
    calculatrice autorisée, schémas propres exigés. Tout le programme tombe, en particulier les
    distributions continues, Gauss, Biot-Savart et Ampère.

    - **Chapitres 1 et 2** : les bases (Coulomb, champ, potentiel, coordonnées, charges totales).
    - **Gauss** est détaillé de zéro : l'idée, les symétries, la méthode en 6 étapes, les cas types.
    - **Biot-Savart et Ampère** : rappel de la méthode et des résultats.
    - **La fin** : les énoncés à réciter et les 10 pièges.

    Lis chaque cas type, puis cache la solution et refais-le seul.

## Chapitre 1 : charges, force, champ, potentiel

Tout le chapitre tient en une chaîne : la force de Coulomb entre deux charges, le champ $\vec E$
(la force par coulomb), le potentiel $V$ (le « relief » dont $\vec E$ descend la pente) et l'énergie.

### Force de Coulomb

$$
\vec F_{1\to 2} = \frac{1}{4\pi\varepsilon_0}\,\frac{q_1 q_2}{r^2}\,\vec u_{12}
\qquad k = \frac{1}{4\pi\varepsilon_0} = 9\times 10^{9}\ \text{SI}
$$

- $\vec u_{12}$ : vecteur unitaire qui va **de $q_1$ vers $q_2$**. $r$ : distance, toujours positive.
- $q_1q_2 > 0$ : **répulsion**, $\vec F$ dans le sens de $\vec u_{12}$. $q_1q_2 < 0$ : **attraction**,
  $\vec F$ opposée à $\vec u_{12}$. On n'ajoute jamais de « − » à la main : on remplace par les valeurs signées.
- Action-réaction : $\vec F_{2\to 1} = -\vec F_{1\to 2}$.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/coulomb.svg"

!!! analogie "Comme la gravité"
    Même forme que la gravitation entre deux masses, mais la force électrique peut aussi repousser.

### Superposition

Avec plusieurs charges, chacune agit comme si les autres n'existaient pas, puis on additionne
les **vecteurs** : $\vec F_{tot} = \vec F_{1\to 3} + \vec F_{2\to 3}$.

!!! methode "Couple par couple"
    1. Attraction ou répulsion (signe du **produit**).
    2. Distance **propre au couple**, calculée sur le schéma (Pythagore si besoin).
    3. Vecteur unitaire propre au couple : $\vec u = \dfrac{\text{arrivée} - \text{départ}}{\text{longueur}}$.
    4. Vecteur force : on distribue le coefficient $k\,q_i q_3 / r^2$ sur chaque composante.
    5. Somme : les $\vec e_x$ ensemble, les $\vec e_y$ ensemble, puis **simplifier**.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/superposition.svg"

!!! example "Triangle 3-4-5"
    $q_1 = +2$ nC en $O$, $q_2 = -5$ nC en $A(4\text{ cm} ; 0)$, $q_3 = +1$ nC en $B(0 ; 3\text{ cm})$.

    - $r_{13} = 3$ cm, $\vec u_{13} = +\vec e_y$ ; répulsion : $\vec F_{1\to3} = +2\times10^{-5}\,\vec e_y$ N.
    - $r_{23} = \sqrt{3^2+4^2} = 5$ cm, $\vec u_{23} = \dfrac{(-4 ; 3)}{5} = -0{,}8\,\vec e_x + 0{,}6\,\vec e_y$ ;
      coefficient $-1{,}8\times10^{-5}$ N, donc $\vec F_{2\to3} = +1{,}44\times10^{-5}\,\vec e_x - 1{,}08\times10^{-5}\,\vec e_y$ N.
    - $\vec F_{tot} = 1{,}44\times10^{-5}\,\vec e_x + 0{,}92\times10^{-5}\,\vec e_y$ N, en haut à droite,
      $\|\vec F_{tot}\| \approx 1{,}71\times10^{-5}$ N.

### Champ électrique

Le champ, c'est l'effet des charges sans la charge qu'on pose en $M$ : $\vec F = q\,\vec E$.

$$
\vec E(M) = \frac{1}{4\pi\varepsilon_0}\,\frac{q}{r^2}\,\vec u \qquad (\vec u \text{ de la charge vers } M)
$$

- $q > 0$ : $\vec E$ **sort** de la charge. $q < 0$ : $\vec E$ **rentre**. Unité : V/m.
- Plusieurs charges : on additionne les vecteurs $\vec E$.
- Charge $q > 0$ posée en $M$ : $\vec F$ a le sens de $\vec E$ ; $q < 0$ : $\vec F$ opposée à $\vec E$.
- Lignes de champ : tangentes à $\vec E$, elles partent des $+$, arrivent sur les $-$, ne se croisent jamais.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/champ-ponctuel.svg"

!!! analogie "Le radiateur"
    Un radiateur chauffe la pièce même si personne n'est là : c'est le champ. Ce que tu ressens en
    entrant dépend aussi de toi : c'est la force.

### Potentiel

$$
V(M) = \frac{1}{4\pi\varepsilon_0}\,\frac{q}{r} \qquad \vec E = -\overrightarrow{\mathrm{grad}}\,V
$$

- $V$ est un **scalaire** : pas de vecteur, on garde le signe de $q$. Plusieurs charges : $V = V_1 + V_2 + \dots$
- $\vec E$ descend la pente de $V$, comme une bille de la montagne vers la vallée. En 1D : $E_x = -\dfrac{\mathrm dV}{\mathrm dx}$.
- Équipotentielles : toujours perpendiculaires aux lignes de champ.

### Énergie

- Énergie potentielle : $E_p = q\,V(M)$.
- Travail de la force électrique de $A$ à $B$ : $W = q\,(V_A - V_B)$.
- Particule partie du repos : $E_c = |q|\,|U|$ (un électron sous 2 V gagne 2 eV $= 3{,}2\times10^{-19}$ J).

### Condensateur plan

Deux armatures $+Q$ et $-Q$, distance $d$, tension $U$.

- Entre les armatures, $\vec E$ est **uniforme**, perpendiculaire aux armatures, du $+$ vers le $-$ : $E = \dfrac{U}{d}$.
- Dehors, $\vec E = \vec 0$ (démontré par Gauss, cas 4).
- Millikan (TD 1) : la goutte est immobile quand $|q|\,E = m\,g$.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/condensateur.svg"

## Chapitre 2 : coordonnées et distributions continues

Quand la charge est étalée, on la découpe en morceaux $\mathrm dq$ et on additionne avec une intégrale.

### Choisir les coordonnées

- Un **plan** ou une boîte : cartésiennes $(x, y, z)$.
- Un **axe** (fil, cylindre, disque) : cylindriques $(r, \theta, z)$, $x = r\cos\theta$, $y = r\sin\theta$.
- Un **centre** (sphère, boule) : sphériques $(r, \theta, \varphi)$, $\theta \in [0, \pi]$ depuis $Oz$, $\varphi \in [0, 2\pi]$ autour de $Oz$.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/coordonnees.svg"

!!! analogie "Le GPS"
    En sphériques, $\theta$ joue le rôle de la latitude (comptée depuis le pôle nord) et $\varphi$ celui de la longitude.

| | Cartésiennes | Cylindriques | Sphériques |
|-|--------------|--------------|------------|
| $\mathrm d\vec l$ | $\mathrm dx, \mathrm dy, \mathrm dz$ | $\mathrm dr,\ r\,\mathrm d\theta,\ \mathrm dz$ | $\mathrm dr,\ r\,\mathrm d\theta,\ r\sin\theta\,\mathrm d\varphi$ |
| $\mathrm dS$ utile | $\mathrm dx\,\mathrm dy$ | latérale $r\,\mathrm d\theta\,\mathrm dz$ ; disque $r\,\mathrm dr\,\mathrm d\theta$ | sphère $r^2\sin\theta\,\mathrm d\theta\,\mathrm d\varphi$ |
| $\mathrm dV$ | $\mathrm dx\,\mathrm dy\,\mathrm dz$ | $r\,\mathrm dr\,\mathrm d\theta\,\mathrm dz$ | $r^2\sin\theta\,\mathrm dr\,\mathrm d\theta\,\mathrm d\varphi$ |

Un déplacement selon un angle, c'est toujours « rayon × d(angle) » : ne jamais oublier le $r$ de $r\,\mathrm d\theta$.
En cylindriques, $r$ est la distance à l'**axe** ; en sphériques, la distance au **centre**.

### Les trois densités

| Charge sur | Densité | Unité | Morceau |
|------------|---------|-------|---------|
| un fil | $\lambda$ | C/m | $\mathrm dq = \lambda\,\mathrm dl$ |
| une surface | $\sigma$ | C/m² | $\mathrm dq = \sigma\,\mathrm dS$ |
| un volume | $\rho$ | C/m³ | $\mathrm dq = \rho\,\mathrm dV$ |

$Q = \int \mathrm dq$. Densité uniforme : $Q$ = densité × (longueur, aire ou volume).

### Les cas types de charge totale

| Distribution | Calcul | $Q$ |
|--------------|--------|-----|
| Disque $R$, $\sigma$ uniforme | $\sigma\int_0^{2\pi}\!\int_0^R r\,\mathrm dr\,\mathrm d\theta$ | $\sigma\pi R^2$ |
| Disque, $\sigma = \sigma_0 r/R$ | $\dfrac{\sigma_0}{R}\int_0^{2\pi}\!\int_0^R r^2\,\mathrm dr\,\mathrm d\theta$ | $\dfrac{2\pi\sigma_0R^2}{3}$ |
| Sphère $R$, $\sigma$ uniforme | $\sigma R^2\int_0^\pi\sin\theta\,\mathrm d\theta\int_0^{2\pi}\mathrm d\varphi$ | $4\pi R^2\sigma$ |
| Demi-sphère, $\sigma$ uniforme | $\theta \in [0, \pi/2]$ | $2\pi R^2\sigma$ |
| Boule $R$, $\rho = \rho_0 r/R$ | $\dfrac{\rho_0}{R}\int_0^R r^3\,\mathrm dr \times 2 \times 2\pi$ | $\pi\rho_0R^3$ |
| Cylindre $R$, $H$, $\rho$ uniforme | $\rho\int r\,\mathrm dr\,\mathrm d\theta\,\mathrm dz$ | $\rho\pi R^2H$ |
| Cylindre creux, $\sigma$ | surface latérale | $2\pi RH\sigma$ |
| Coque épaisse $R_1 < r < R_2$, $\rho$ | — | $\rho\,\tfrac43\pi(R_2^3 - R_1^3)$ |

Intégrales qui reviennent : $\int_0^\pi\sin\theta\,\mathrm d\theta = 2$ ; $\int_0^{\pi/2}\sin\theta\,\mathrm d\theta = 1$ ; $\int_0^{2\pi}\mathrm d\varphi = 2\pi$.

## Gauss : l'idée

Gauss sert à calculer $\vec E$ sans intégrale compliquée, quand la distribution est très
symétrique (sphère, cylindre ou fil, plan) : on compte « combien de champ sort » d'une surface fermée.

### Le flux

$$
\Phi = E \times S \times \cos\alpha
$$

- $\vec E$ perpendiculaire à la surface (parallèle à la normale) : $\Phi = E\,S$.
- $\vec E$ le long de la surface : $\Phi = 0$.
- Unité du flux électrique : V·m.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/flux.svg"

!!! analogie "La pluie à travers une fenêtre"
    Fenêtre face à la pluie : beaucoup d'eau passe. Fenêtre parallèle à la pluie : rien ne passe.

### L'énoncé, à savoir par cœur

!!! theoreme "Théorème de Gauss"
    Le flux du champ électrique à travers **toute surface fermée** $S$ est égal à la charge
    contenue **à l'intérieur** de $S$, divisée par $\varepsilon_0$ :

    $$
    \Phi(\vec E) = \oint\!\!\!\oint_{S} \vec E\cdot\mathrm d\vec S = \frac{Q_{int}}{\varepsilon_0}
    $$

- La **surface de Gauss** est fermée, orientée vers l'extérieur, imaginaire : c'est toi qui la choisis.
- Seules les charges **intérieures** comptent ; les charges extérieures donnent un flux total nul.

!!! analogie "La pièce chauffée"
    La chaleur qui sort par les murs ne dépend que des radiateurs **dans** la pièce, pas de la forme de la pièce.

## Symétries et invariances : la forme de $\vec E$

C'est toujours la première question d'un exo, et elle rapporte des points à elle seule.

- **Invariances → la variable** : invariance par translation selon $x$ (ou rotation de $\theta$) ⇒ $\vec E$ ne dépend pas de $x$ (ou de $\theta$).
- **Symétries → la direction** : plan de symétrie des charges contenant $M$ ⇒ $\vec E(M)$ **dans** ce plan.
  Deux plans ⇒ $\vec E$ porté par leur intersection.

| Distribution | Invariances | Plans de symétrie par $M$ | Forme |
|--------------|-------------|---------------------------|-------|
| Sphère, boule (centre $O$) | rotations $\theta$, $\varphi$ | $(M,\vec e_r,\vec e_\theta)$, $(M,\vec e_r,\vec e_\varphi)$ | $E(r)\,\vec e_r$ |
| Fil, cylindre infini ($Oz$) | translation $z$, rotation $\theta$ | $(M,\vec e_r,\vec e_z)$, $(M,\vec e_r,\vec e_\theta)$ | $E(r)\,\vec e_r$ |
| Plan infini $z = 0$ | translations $x$, $y$ | $(M,\vec e_x,\vec e_z)$, $(M,\vec e_y,\vec e_z)$ | $E(z)\,\vec e_z$ |

!!! methode "Phrases types (fil infini)"
    1. « La distribution est invariante par translation selon $z$ et par rotation selon $\theta$, donc $E$ ne dépend que de $r$. »
    2. « Les plans $(M,\vec e_r,\vec e_z)$ et $(M,\vec e_r,\vec e_\theta)$ sont plans de symétrie, donc $\vec E(M)$ est porté par $\vec e_r$. »
    3. « Conclusion : $\vec E(M) = E(r)\,\vec e_r$. »

!!! piege "C'est l'inverse pour $\vec B$"
    Un plan de symétrie des **courants** donne $\vec B$ **perpendiculaire** au plan : $\vec B$ tourne autour d'un fil ($\vec e_\theta$), $\vec E$ s'en écarte ($\vec e_r$).

## Gauss : la méthode en 6 étapes

!!! methode "Toujours la même recette"
    1. **Schéma et coordonnées**.
    2. **Forme de $\vec E$** : invariances et symétries.
    3. **Surface de Gauss** fermée, passant par $M$, de la forme de la symétrie.
    4. **Flux** : $E$ × aire des faces traversées ; 0 sur les faces où $\vec E$ est le long.
    5. **$Q_{int}$** : seulement l'intérieur. $M$ dans la zone chargée ⇒ on s'arrête à $r$, pas à $R$. **Un cas par région.**
    6. **Égaler, isoler $E$**, écrire le résultat en **vecteur**.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/surfaces-gauss.svg"

| Distribution | Surface de Gauss | Flux |
|--------------|------------------|------|
| Sphère, boule | sphère de rayon $r$ | $4\pi r^2\,E(r)$ |
| Fil, cylindre | cylindre $r$, $H$ (bases : 0) | $2\pi rH\,E(r)$ |
| Plan | cylindre traversant, section $S$ (côté : 0) | $2S\,E(z)$ |

## Gauss : les cas types corrigés

### Cas 1 : boule $R$, $\rho$ uniforme

Sphère de Gauss de rayon $r$ : $4\pi r^2 E(r) = Q_{int}/\varepsilon_0$.

- $r < R$ : $Q_{int} = \rho\,\tfrac43\pi r^3$ ; $r > R$ : $Q_{int} = \rho\,\tfrac43\pi R^3 = Q$.

$$
\vec E = \frac{\rho\,r}{3\varepsilon_0}\,\vec e_r \ (r < R)
\qquad
\vec E = \frac{\rho R^3}{3\varepsilon_0 r^2}\,\vec e_r = \frac{Q}{4\pi\varepsilon_0 r^2}\,\vec e_r \ (r > R)
$$

Continu en $r = R$. **Coque** chargée en surface : $\vec E = \vec 0$ dedans, même résultat dehors.
**$\rho$ non uniforme** : $Q_{int} = \int \rho\,4\pi r^2\,\mathrm dr$, en gardant $\rho$ dans l'intégrale.

### Cas 2 : fil infini $\lambda$

Cylindre $r$, $H$ : flux $2\pi rH\,E(r)$, $Q_{int} = \lambda H$.

$$
\vec E = \frac{\lambda}{2\pi\varepsilon_0\,r}\,\vec e_r
$$

Cylindre plein $R$, $\rho$ : dedans $Q_{int} = \rho\pi r^2H$ ⇒ $E = \dfrac{\rho r}{2\varepsilon_0}$ ; dehors $Q_{int} = \rho\pi R^2H$.

### Cas 3 : plan infini $\sigma$

Cylindre traversant de section $S$ : flux $2S\,E(z)$ (**les deux bases**), $Q_{int} = \sigma S$.

$$
\vec E = \frac{\sigma}{2\varepsilon_0}\,\vec e_z\ (z > 0) \qquad \vec E = -\frac{\sigma}{2\varepsilon_0}\,\vec e_z\ (z < 0)
$$

Le champ ne dépend pas de la distance au plan.

### Cas 4 : condensateur plan ($+\sigma$ en $z = 0$, $-\sigma$ en $z = e$)

Superposition des deux plans (TD 3, problème 1) :

| Zone | Plan $+\sigma$ | Plan $-\sigma$ | Total |
|------|----------------|----------------|-------|
| $z < 0$ | $-\dfrac{\sigma}{2\varepsilon_0}\vec e_z$ | $+\dfrac{\sigma}{2\varepsilon_0}\vec e_z$ | $\vec 0$ |
| $0 < z < e$ | $+\dfrac{\sigma}{2\varepsilon_0}\vec e_z$ | $+\dfrac{\sigma}{2\varepsilon_0}\vec e_z$ | $\dfrac{\sigma}{\varepsilon_0}\vec e_z$ |
| $z > e$ | $+\dfrac{\sigma}{2\varepsilon_0}\vec e_z$ | $-\dfrac{\sigma}{2\varepsilon_0}\vec e_z$ | $\vec 0$ |

$U = \dfrac{\sigma e}{\varepsilon_0}$ et $C = \dfrac{Q}{U} = \dfrac{\varepsilon_0 S}{e}$.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/condensateur-superposition.svg"

**Condensateur cylindrique** ($R_1 < R_2$) : entre les armatures $E = \dfrac{\lambda}{2\pi\varepsilon_0 r}$ ; dedans et dehors $Q_{int} = 0$ ⇒ $\vec E = \vec 0$.

## Rappel : Biot-Savart

Calcul direct de $\vec B$, morceau de fil par morceau de fil (spire, demi-spire, circuit en morceaux).

$$
\mathrm d\vec B(M) = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm d\vec l\wedge\overrightarrow{PM}}{PM^3}
\qquad \mu_0 = 4\pi\times10^{-7}\ \text{H/m}
$$

- $\mathrm d\vec B$ est **perpendiculaire** à $\mathrm d\vec l$ et à $\overrightarrow{PM}$. Sens : main droite / tire-bouchon.
- Morceau rectiligne **aligné avec $M$** : contribution nulle.
- Arc **centré en $M$** : $PM = R$ constant, intégrale immédiate.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/biot-savart.svg"

| Situation | $B$ |
|-----------|-----|
| Spire $R$, au centre | $\dfrac{\mu_0 I}{2R}$ |
| Demi-spire, au centre | $\dfrac{\mu_0 I}{4R}$ |
| Arc d'angle $\theta_0$, au centre | $\dfrac{\mu_0 I\theta_0}{4\pi R}$ |
| Spire, sur l'axe en $z$ | $\dfrac{\mu_0 IR^2}{2(R^2+z^2)^{3/2}}$ |
| Fil infini | $\dfrac{\mu_0 I}{2\pi r}\,\vec e_\theta$ |

Charge ponctuelle (Liénard, atome d'hydrogène du TD 4) : même formule avec $q\vec v$ à la place de $I\,\mathrm d\vec l$.

## Rappel : Ampère

Ampère, c'est Gauss pour $\vec B$ : contour fermé, circulation, courant enlacé.

!!! theoreme "Théorème d'Ampère"
    La circulation de $\vec B$ le long de tout contour fermé orienté $\mathcal C$ vaut $\mu_0$ fois la
    somme **algébrique** des courants enlacés :

    $$
    \Gamma_{\mathcal C}(\vec B) = \oint_{\mathcal C}\vec B\cdot\mathrm d\vec l = \mu_0\,I_{enl}
    $$

!!! methode "Les 6 étapes (problème à axe)"
    1. Schéma, cylindriques.
    2. Invariances $z$, $\theta$ ; plan $(M,\vec e_r,\vec e_z)$ de symétrie ⇒ $\vec B = B(r)\,\vec e_\theta$.
    3. Contour : cercle de rayon $r$ d'axe $Oz$, orienté selon $\vec e_\theta$.
    4. Circulation $= 2\pi r\,B(r)$.
    5. $I_{enl}$ région par région (fraction d'aire si uniforme).
    6. $B(r) = \dfrac{\mu_0 I_{enl}}{2\pi r}$, en vecteur.

--8<-- "docs/physique-elec/champs-em/cours/_schemas/ampere.svg"

### Câble coaxial (TD 5)

Âme $R_1$ (courant $I$), gaine $R_2 < r < R_3$ (courant $-I$).

| Région | $I_{enl}$ | $B(r)$ |
|--------|-----------|--------|
| $r < R_1$ | $I\dfrac{r^2}{R_1^2}$ | $\dfrac{\mu_0 I r}{2\pi R_1^2}$ |
| $R_1 < r < R_2$ | $I$ | $\dfrac{\mu_0 I}{2\pi r}$ |
| $R_2 < r < R_3$ | $I - I\dfrac{r^2 - R_2^2}{R_3^2 - R_2^2}$ | $\dfrac{\mu_0 I}{2\pi r}\cdot\dfrac{R_3^2 - r^2}{R_3^2 - R_2^2}$ |
| $r > R_3$ | $0$ | $0$ |

## Questions de cours et pièges

### Questions de cours probables

- [ ] Énoncer Gauss (surface **fermée**, orientée vers l'extérieur, flux $= Q_{int}/\varepsilon_0$).
- [ ] Énoncer Ampère (contour **fermé**, circulation $= \mu_0 \times$ somme algébrique des courants enlacés).
- [ ] Écrire Biot-Savart et dire ce que sont $P$, $M$, $\mathrm d\vec l$.
- [ ] Principe de symétrie : $\vec E$ **dans** un plan de symétrie des charges ; $\vec B$ **perpendiculaire** à un plan de symétrie des courants.
- [ ] Principe d'invariance : invariance selon une coordonnée ⇒ le champ n'en dépend pas.
- [ ] Flux nul ne veut **pas** dire champ nul ; le flux ne dépend que de $Q_{int}$.
- [ ] $\mathrm dV$ en cylindriques et sphériques, avec les bornes.
- [ ] $\vec E$ vs $\vec B$ : lignes ouvertes vs fermées, flux de $\vec B$ à travers une surface fermée $= 0$.

### Les 10 pièges

!!! piege "À relire la veille"
    1. Norme toujours positive : $|q|$.
    2. $r$ est une **distance**, toujours positive.
    3. $\vec E$ va du $+$ vers le $-$.
    4. Un seul « − » dans $E_x = -\mathrm dV/\mathrm dx$.
    5. Remplacer par les valeurs de l'exo, pas celles de l'exemple.
    6. Direction précise : « selon $-\vec e_y$ », jamais « vers $O$ ».
    7. **Finir la simplification** ($\sqrt{25} = 5$, regrouper les $\vec e_x$ et les $\vec e_y$).
    8. Garder la densité ($\rho$, $\sigma$, $\lambda$) dans l'intégrale.
    9. Attraction ou répulsion avec le **produit signé** $q_1q_2$, pas $q^2$.
    10. Une distance par couple : $r_{13} \ne r_{23}$.

    **Gauss / Ampère** : $M$ dans la zone chargée ⇒ s'arrêter à $r$ ; plan infini ⇒ $2SE$ ; un cas par région ; résultat en vecteur.
