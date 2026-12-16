"""Génère les schémas SVG de la fiche DE de Fonctions de plusieurs variables (SM302P).

Chaque schéma est écrit sur une seule ligne dans
docs/maths/fonctions-plusieurs-variables/fiches/_schemas/<nom>.svg, sous la forme
<figure class="schema">…</figure>, puis inclus dans la fiche avec pymdownx.snippets :

    --8<-- "docs/maths/fonctions-plusieurs-variables/fiches/_schemas/fubini.svg"

Mêmes conventions que outils/schemas_champs_em.py : couleurs en `currentColor` + classes
(c-pos, c-neg, c-acc, c-ok, c-warn, c-mut) définies dans docs/stylesheets/extra.css,
pour suivre le thème clair / sombre.

Usage : python outils/schemas_fdpv.py   (bibliothèque standard uniquement)
"""
from __future__ import annotations

import math
import re
from pathlib import Path

SORTIE = Path(__file__).resolve().parent.parent / "docs/maths/fonctions-plusieurs-variables/fiches/_schemas"


def f(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


class Repere:
    """Passage des coordonnées mathématiques aux pixels du SVG."""

    def __init__(self, ox: float, oy: float, echelle: float):
        self.ox, self.oy, self.e = ox, oy, echelle

    def p(self, x: float, y: float) -> tuple[float, float]:
        return self.ox + x * self.e, self.oy - y * self.e

    def chemin(self, pts, ferme=False) -> str:
        d = " ".join(("M" if i == 0 else "L") + f(a) + " " + f(b) for i, (a, b) in enumerate(self.p(x, y) for x, y in pts))
        return d + (" Z" if ferme else "")


# --------------------------------------------------------------------------- primitives
def ligne(x1, y1, x2, y2, cls="c-mut", w=1.4, tirets=False):
    t = ' stroke-dasharray="6 5"' if tirets else ""
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="currentColor" stroke-width="{w}"{t} class="{cls}"/>'


def path(d, cls="c-acc", w=2.2, remplir=False, opacite=0.18, tirets=False):
    t = ' stroke-dasharray="6 5"' if tirets else ""
    if remplir:
        return f'<path d="{d}" fill="currentColor" fill-opacity="{opacite}" stroke="none" class="{cls}"/>'
    return f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{w}"{t} stroke-linejoin="round" class="{cls}"/>'


def fleche(x1, y1, x2, y2, cls="c-warn", w=2.4):
    a = math.atan2(y2 - y1, x2 - x1)
    L = 9
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a)
    p1 = (bx + 4.5 * math.sin(a), by - 4.5 * math.cos(a))
    p2 = (bx - 4.5 * math.sin(a), by + 4.5 * math.cos(a))
    return (ligne(x1, y1, bx, by, cls, w)
            + f'<path d="M{f(x2)} {f(y2)} L{f(p1[0])} {f(p1[1])} L{f(p2[0])} {f(p2[1])} Z" fill="currentColor" class="{cls}"/>')


def point(x, y, cls="c-pos", r=4.5, creux=False):
    if creux:
        return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="none" stroke="currentColor" stroke-width="2" class="{cls}"/>'
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="currentColor" class="{cls}"/>'


def texte(x, y, t, cls="", taille=14, ancre="middle", gras=False, italique=False):
    g = ' font-weight="700"' if gras else ""
    i = ' font-style="italic"' if italique else ""
    c = f' class="{cls}"' if cls else ""
    halo = f'<text x="{f(x)}" y="{f(y)}" font-size="{taille}" text-anchor="{ancre}"{g}{i} class="halo">{t}</text>'
    return halo + f'<text x="{f(x)}" y="{f(y)}" font-size="{taille}" text-anchor="{ancre}"{g}{i} fill="currentColor"{c}>{t}</text>'


def axes(R: Repere, xmin, xmax, ymin, ymax, nx="x", ny="y"):
    x0, y0 = R.p(xmin, 0)
    x1, _ = R.p(xmax, 0)
    _, ya = R.p(0, ymin)
    xb, yb = R.p(0, ymax)
    return (fleche(x0, y0, x1, y0, "c-mut", 1.3) + fleche(xb, ya, xb, yb, "c-mut", 1.3)
            + texte(x1 - 6, y0 + 18, nx, "c-mut", 14, italique=True)
            + texte(xb - 12, yb + 12, ny, "c-mut", 14, italique=True))


def texte_brut(t: str) -> str:
    """La légende est du HTML brut (pas de MathJax) : on convertit le petit LaTeX en Unicode."""
    t = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"\1/\2", t)
    t = re.sub(r"\\sqrt\s*\{?([a-z])\}?", r"√\1", t)
    for a, b in [("\\nabla", "∇"), ("\\lambda", "λ"), ("\\theta", "θ"), ("\\times", "×"), ("\\leq", "≤"),
                 ("\\cos", "cos "), ("\\sin", "sin "), ("\\ln", "ln"), ("\\,", " "), ("^2", "²"),
                 ("_1", "₁"), ("_2", "₂"), ("**", ""), ("$", ""), ("{", ""), ("}", "")]:
        t = t.replace(a, b)
    t = t.replace("∇ ", "∇").replace("cos ", " cos ").replace("sin ", " sin ")
    return re.sub(r" +", " ", t)


def figure(nom, largeur, hauteur, label, contenu, legende):
    legende = texte_brut(legende)
    svg = (f'<figure class="schema"><svg viewBox="0 0 {largeur} {hauteur}" width="{largeur}" role="img" '
           f'aria-label="{label}" xmlns="http://www.w3.org/2000/svg">{contenu}</svg>'
           f'<figcaption>{legende}</figcaption></figure>')
    SORTIE.mkdir(parents=True, exist_ok=True)
    (SORTIE / f"{nom}.svg").write_text(svg + "\n", encoding="utf-8")


def echantillon(fn, a, b, n=80):
    return [(a + (b - a) * k / n, fn(a + (b - a) * k / n)) for k in range(n + 1)]


# --------------------------------------------------------------------------- schémas
def domaine():
    R = Repere(250, 160, 52)
    s = axes(R, -2.6, 3.0, -2.6, 2.6)
    # zone : x > y² et x² + y² < 4  →  pour chaque y, x de y² à sqrt(4 - y²)
    yl = math.sqrt((-1 + math.sqrt(17)) / 2)  # intersection y² = sqrt(4 - y²)
    bas = [(t * t, t) for t in [-yl + 2 * yl * k / 60 for k in range(61)]]
    arc = [(2 * math.cos(a), 2 * math.sin(a)) for a in [math.asin(yl / 2) - 2 * math.asin(yl / 2) * k / 60 for k in range(61)]]
    s += path(R.chemin(bas + arc, True), "c-ok", remplir=True, opacite=0.25)
    s += path(R.chemin([(2 * math.cos(2 * math.pi * k / 120), 2 * math.sin(2 * math.pi * k / 120)) for k in range(121)]), "c-neg", 2, tirets=True)
    s += path(R.chemin([(t * t, t) for t in [-1.65 + 3.3 * k / 80 for k in range(81)]]), "c-pos", 2, tirets=True)
    s += point(*R.p(1, 0), "c-ok")
    s += texte(*R.p(0.95, -0.42), "test (1, 0) : 1 &gt; 0 ✓", "c-ok", 12, "start")
    s += point(*R.p(1, 1), "c-warn", creux=True)
    s += texte(*R.p(0.85, 1.2), "(1, 1) : 1 &gt; 1 ✗", "c-warn", 12, "end")
    s += texte(*R.p(-2.0, 2.15), "x² + y² = 4", "c-neg", 13, "start")
    s += texte(*R.p(2.5, 1.05), "x = y²", "c-pos", 13, "start")
    s += texte(470, 60, "Conditions strictes", "c-mut", 13, "start", gras=True)
    s += texte(470, 80, "→ bords en pointillés", "c-mut", 13, "start")
    s += texte(470, 112, "Zone verte = domaine", "c-ok", 13, "start", gras=True)
    s += texte(470, 132, "intérieur du cercle", "c-mut", 13, "start")
    s += texte(470, 150, "ET dans le creux", "c-mut", 13, "start")
    s += texte(470, 168, "de la parabole", "c-mut", 13, "start")
    figure("domaine", 640, 310, "Domaine de ln(x − y²)/√(4 − x² − y²)", s,
           "Domaine de ln(x − y²) / √(4 − x² − y²) : chaque condition est une courbe, un point test dit de quel côté on est, "
           "l'intersection est le domaine. Inégalités strictes : bords exclus (pointillés).")


def limite():
    R = Repere(250, 150, 95)
    s = axes(R, -1.9, 2.0, -1.2, 1.3)
    for m, cls in [(0, "c-neg"), (1, "c-neg"), (-0.6, "c-neg")]:
        s += path(R.chemin([(-1.6, -1.6 * m), (1.6, 1.6 * m)]), cls, 1.8)
    s += path(R.chemin(echantillon(lambda x: x * x, -1.1, 1.1)), "c-warn", 2.4)
    s += point(*R.p(0, 0), "c-pos", 5)
    s += texte(*R.p(1.62, 1.68), "y = x", "c-neg", 13, "start")
    s += texte(*R.p(1.62, 0.08), "y = 0", "c-neg", 13, "start")
    s += texte(*R.p(1.0, -1.05), "y = mx", "c-neg", 13, "start")
    s += texte(*R.p(-1.55, 1.1), "y = x²", "c-warn", 13, "start", gras=True)
    s += texte(470, 50, "1. Remplacer", "", 13, "start", gras=True)
    s += texte(470, 70, "   0/0 ? on continue", "c-mut", 13, "start")
    s += texte(470, 100, "2. Réfuter : 2 chemins,", "c-neg", 13, "start", gras=True)
    s += texte(470, 120, "   2 valeurs ⇒ pas de lim.", "c-neg", 13, "start")
    s += texte(470, 150, "3. Piège : droites OK", "c-warn", 13, "start", gras=True)
    s += texte(470, 170, "   mais parabole ≠", "c-warn", 13, "start")
    s += texte(470, 200, "4. Prouver : majoration", "c-ok", 13, "start", gras=True)
    s += texte(470, 220, "   ou polaires r·(borné)", "c-ok", 13, "start")
    figure("limite", 660, 270, "Chemins vers l'origine pour étudier une limite", s,
           "Limite en $(0, 0)$ : les chemins servent seulement à **réfuter**. Pour **prouver**, il faut une majoration ou les polaires.")


def gradient():
    R = Repere(200, 150, 38)
    s = axes(R, -3.6, 3.8, -3.4, 3.4)
    for r in [1, 2, 3]:
        s += path(R.chemin([(r * math.cos(2 * math.pi * k / 100), r * math.sin(2 * math.pi * k / 100)) for k in range(101)]), "c-mut", 1.4)
        s += texte(*R.p(r * 0.72 + 0.05, -r * 0.72 - 0.25), f"f = {r * r}", "c-mut", 11, "start")
    a = math.radians(45)
    px, py = R.p(2 * math.cos(a), 2 * math.sin(a))
    s += point(px, py, "c-pos")
    s += fleche(px, py, px + 60, py - 60, "c-warn")
    s += texte(px + 66, py - 64, "∇f", "c-warn", 15, "start", gras=True)
    s += path(R.chemin([(2 * math.cos(a) - 1.2, 2 * math.sin(a) + 1.2), (2 * math.cos(a) + 1.2, 2 * math.sin(a) - 1.2)]), "c-neg", 1.8, tirets=True)
    s += texte(*R.p(2 * math.cos(a) + 1.25, 2 * math.sin(a) - 1.45), "tangente", "c-neg", 12, "start")
    s += texte(400, 60, "f = x² + y² : niveaux = cercles", "", 13, "start", gras=True)
    s += texte(400, 90, "∇f ⊥ courbe de niveau", "c-warn", 13, "start")
    s += texte(400, 110, "∇f = sens de plus forte montée", "c-warn", 13, "start")
    s += texte(400, 140, "Plan tangent en (a, b) :", "", 13, "start", gras=True)
    s += texte(400, 160, "z = f + f_x(x−a) + f_y(y−b)", "c-mut", 13, "start")
    s += texte(400, 190, "D_u f = ∇f · u  (u unitaire)", "c-acc", 13, "start")
    figure("gradient", 660, 300, "Gradient perpendiculaire aux courbes de niveau", s,
           "Le gradient est perpendiculaire aux courbes de niveau et pointe vers les valeurs croissantes. "
           "Pour une dérivée directionnelle, **normer** le vecteur avant le produit scalaire.")


def fubini():
    R = Repere(110, 250, 200)
    s = axes(R, -0.25, 1.35, -0.12, 1.15)
    s += path(R.chemin(echantillon(lambda x: x, 0, 1) + echantillon(lambda x: x * x, 1, 0)[::-1][::-1], True), "c-ok", remplir=True, opacite=0.22)
    s += path(R.chemin(echantillon(lambda x: x, -0.05, 1.12)), "c-neg", 2.2)
    s += path(R.chemin(echantillon(lambda x: x * x, -0.05, 1.07)), "c-pos", 2.2)
    x = 0.55
    s += path(R.chemin([(x, x * x), (x, x)]), "c-warn", 4)
    s += ligne(*R.p(x, 0), *R.p(x, x * x), "c-mut", 1.2, True)
    s += texte(*R.p(x, -0.08), "x fixé", "c-warn", 12)
    s += texte(*R.p(0.38, 0.72), "haut : y = x", "c-neg", 13, "end", gras=True)
    s += texte(*R.p(x + 0.09, x * x - 0.06), "bas : y = x²", "c-pos", 13, "start", gras=True)
    s += point(*R.p(0, 0), "c-acc")
    s += point(*R.p(1, 1), "c-acc")
    s += texte(*R.p(0.0, -0.08), "a = 0", "c-acc", 12)
    s += texte(*R.p(1.0, -0.08), "b = 1", "c-acc", 12)
    s += ligne(*R.p(1, 0), *R.p(1, 1), "c-mut", 1.2, True)
    s += texte(420, 50, "Tranches verticales", "", 14, "start", gras=True)
    s += texte(420, 78, "1. Dessiner, intersections → a, b", "c-mut", 13, "start")
    s += texte(420, 100, "2. x fixé : y du bas au haut", "c-warn", 13, "start")
    s += texte(420, 122, "3. Puis x de a à b", "c-acc", 13, "start")
    s += texte(420, 160, "∫₀¹ ( ∫ₓ²ˣ f dy ) dx", "", 16, "start", gras=True)
    s += texte(420, 192, "intérieure : bornes = fonctions", "c-mut", 12, "start")
    s += texte(420, 210, "extérieure : bornes = nombres", "c-mut", 12, "start")
    figure("fubini", 680, 290, "Tranche verticale entre y = x² et y = x", s,
           "Fubini sur un domaine entre deux courbes : on fixe $x$, la tranche va de la courbe du **bas** à celle du **haut**, "
           "puis $x$ parcourt $[a, b]$. Pour inverser l'ordre : tranches horizontales, $y$ de 0 à 1 et $x$ de $y$ à $\\sqrt y$.")


def polaires():
    R = Repere(170, 170, 55)
    s = axes(R, -0.6, 3.2, -0.6, 3.0)
    t1, t2 = 0.0, math.pi / 2
    ext = [(2.5 * math.cos(t1 + (t2 - t1) * k / 60), 2.5 * math.sin(t1 + (t2 - t1) * k / 60)) for k in range(61)]
    inn = [(1.2 * math.cos(t2 - (t2 - t1) * k / 60), 1.2 * math.sin(t2 - (t2 - t1) * k / 60)) for k in range(61)]
    s += path(R.chemin(ext + inn, True), "c-ok", remplir=True, opacite=0.22)
    s += path(R.chemin(ext), "c-ok", 2)
    s += path(R.chemin(inn), "c-ok", 2)
    a = math.radians(35)
    s += fleche(*R.p(0, 0), *R.p(1.9 * math.cos(a), 1.9 * math.sin(a)), "c-warn", 2)
    s += texte(*R.p(0.95 * math.cos(a) - 0.12, 0.95 * math.sin(a) + 0.2), "r", "c-warn", 15, italique=True, gras=True)
    arc = [(0.6 * math.cos(a * k / 20), 0.6 * math.sin(a * k / 20)) for k in range(21)]
    s += path(R.chemin(arc), "c-acc", 1.8)
    s += texte(*R.p(0.75, 0.18), "θ", "c-acc", 15, "start", italique=True)
    # petit élément r dr dθ
    r0, dr, th0, dth = 1.9, 0.3, math.radians(55), math.radians(12)
    el = ([((r0) * math.cos(th0 + dth * k / 10), (r0) * math.sin(th0 + dth * k / 10)) for k in range(11)]
          + [((r0 + dr) * math.cos(th0 + dth - dth * k / 10), (r0 + dr) * math.sin(th0 + dth - dth * k / 10)) for k in range(11)])
    s += path(R.chemin(el, True), "c-pos", remplir=True, opacite=0.7)
    s += texte(*R.p(2.35, 2.45), "aire ≈ r dr dθ", "c-pos", 12, "start", gras=True)
    s += texte(*R.p(1.2, -0.25), "1", "c-mut", 12)
    s += texte(*R.p(2.5, -0.25), "2,5", "c-mut", 12)
    s += texte(400, 50, "Disque, couronne, secteur, x² + y²", "", 13, "start", gras=True)
    s += texte(400, 74, "x = r cos θ,  y = r sin θ", "c-mut", 13, "start")
    s += texte(400, 98, "dx dy = r dr dθ  ← le r !", "c-pos", 14, "start", gras=True)
    s += texte(400, 132, "Ici : 1,2 ≤ r ≤ 2,5", "c-ok", 13, "start")
    s += texte(400, 152, "       0 ≤ θ ≤ π/2", "c-ok", 13, "start")
    s += texte(400, 186, "Le domaine devient un rectangle", "c-mut", 12, "start")
    s += texte(400, 204, "en (r, θ) : bornes = nombres", "c-mut", 12, "start")
    figure("polaires", 660, 230, "Quart de couronne en coordonnées polaires", s,
           "En polaires, un morceau de couronne devient un rectangle $[r_1, r_2] \\times [\\theta_1, \\theta_2]$. "
           "Le petit élément a pour aire $r\\,dr\\,d\\theta$ : c'est le jacobien. Ellipse $\\frac{x^2}{a^2} + \\frac{y^2}{b^2} \\leq 1$ : "
           "$x = a\\,r\\cos\\theta$, $y = b\\,r\\sin\\theta$, élément $ab\\,r\\,dr\\,d\\theta$.")


def extrema():
    s = ""
    panneaux = [
        ("Minimum", "AC − B² &gt; 0, A &gt; 0", "c-ok", "min"),
        ("Maximum", "AC − B² &gt; 0, A &lt; 0", "c-neg", "max"),
        ("Point selle", "AC − B² &lt; 0", "c-warn", "selle"),
    ]
    for i, (titre, cond, cls, kind) in enumerate(panneaux):
        cx = 110 + i * 220
        R = Repere(cx, 140, 30)
        if kind in ("min", "max"):
            for r in [0.8, 1.6, 2.4]:
                s += path(R.chemin([(1.3 * r * math.cos(2 * math.pi * k / 80), r * math.sin(2 * math.pi * k / 80)) for k in range(81)]), cls, 1.5)
        else:
            for c in [0.8, 2.2]:
                for sg in (1, -1):
                    pts = [(sg * math.sqrt(c + y * y), y) for y in [-2.6 + 5.2 * k / 60 for k in range(61)]]
                    pts = [(x, y) for x, y in pts if abs(x) < 3.2]
                    s += path(R.chemin(pts), cls, 1.5)
                    pts = [(x, sg * math.sqrt(c + x * x)) for x in [-3.0 + 6 * k / 60 for k in range(61)]]
                    pts = [(x, y) for x, y in pts if abs(y) < 2.7]
                    s += path(R.chemin(pts), "c-mut", 1.2, tirets=True)
        s += point(*R.p(0, 0), cls, 5)
        s += texte(cx, 40, titre, cls, 15, gras=True)
        s += texte(cx, 250, cond, "", 13)
    s += texte(330, 282, "A = f_xx, B = f_xy, C = f_yy au point critique.  AC − B² = 0 : on ne sait pas → signe de f(a+h, b+k) − f(a, b)", "c-mut", 11.5)
    figure("extrema", 660, 300, "Courbes de niveau autour d'un minimum, d'un maximum et d'un point selle", s,
           "Autour d'un extremum, les courbes de niveau sont des ellipses fermées ; autour d'un point selle, des hyperboles "
           "(ça monte dans une direction, ça descend dans l'autre).")


def lagrange():
    R = Repere(230, 160, 60)
    s = axes(R, -2.3, 2.6, -2.2, 2.3)
    s += path(R.chemin([(1.5 * math.cos(2 * math.pi * k / 120), 1.5 * math.sin(2 * math.pi * k / 120)) for k in range(121)]), "c-pos", 2.6)
    s += texte(*R.p(0.9, -1.75), "contrainte g = 0", "c-pos", 13, "start", gras=True)
    # niveaux de f = x + y (droites)
    for c in [-2.12, -1, 0, 1, 2.12]:
        s += path(R.chemin([(c / 2 - 1.6, c / 2 + 1.6), (c / 2 + 1.6, c / 2 - 1.6)]), "c-neg", 1.3 if abs(c) < 2 else 2.2, tirets=abs(c) < 2)
    t = 1.5 / math.sqrt(2)
    for sg, nom in [(1, "max"), (-1, "min")]:
        px, py = R.p(sg * t, sg * t)
        s += point(px, py, "c-ok", 5.5)
        s += fleche(px, py, px + 34, py - 34, "c-warn", 2.4)
        s += fleche(px, py, px + sg * 52, py - sg * 52, "c-acc", 1.6)
        s += texte(px + sg * 30 + (14 if sg > 0 else -60), py - sg * 46, nom, "c-ok", 14, "start", gras=True)
    s += texte(*R.p(1.65, 2.2), "f = cste", "c-neg", 12, "start")
    s += texte(*R.p(-2.25, 2.1), "∇f (rouge), ∇g (violet)", "c-mut", 11, "start")
    s += texte(450, 54, "Extremum sous contrainte :", "", 13, "start", gras=True)
    s += texte(450, 76, "le niveau de f TOUCHE la", "c-mut", 13, "start")
    s += texte(450, 96, "contrainte sans la traverser", "c-mut", 13, "start")
    s += texte(450, 128, "⇒ ∇f ∥ ∇g", "c-warn", 15, "start", gras=True)
    s += texte(450, 152, "f_x = λ g_x", "c-acc", 13, "start")
    s += texte(450, 172, "f_y = λ g_y", "c-acc", 13, "start")
    s += texte(450, 192, "g = 0", "c-acc", 13, "start")
    s += texte(450, 224, "Cercle = compact :", "", 13, "start", gras=True)
    s += texte(450, 244, "comparer les valeurs", "c-mut", 13, "start")
    figure("lagrange", 680, 300, "Multiplicateurs de Lagrange : tangence entre courbe de niveau et contrainte", s,
           "Exemple : $f = x + y$ sur le cercle $x^2 + y^2 = r^2$. Aux extrema, la droite de niveau est **tangente** au cercle, "
           "donc $\\nabla f$ et $\\nabla g$ sont colinéaires : $\\nabla f = \\lambda\\nabla g$.")


def compact():
    R = Repere(90, 250, 68)
    s = axes(R, -0.4, 4.4, -0.3, 3.4)
    A, B, C = (0, 0), (4, 0), (0, 3)
    s += path(R.chemin([A, B, C], True), "c-ok", remplir=True, opacite=0.18)
    s += path(R.chemin([A, B]), "c-neg", 2.6)
    s += path(R.chemin([A, C]), "c-pos", 2.6)
    s += path(R.chemin([B, C]), "c-acc", 2.6)
    for P, nom, dx, dy in [(A, "coin", -32, 18), (B, "coin", 0, 20), (C, "coin", -34, -4)]:
        x, y = R.p(*P)
        s += point(x, y, "c-warn", 6)
        s += texte(x + dx, y + dy, nom, "c-warn", 12, "start" if dx >= 0 else "start", gras=True)
    s += point(*R.p(1.0, 0.8), "c-ok", 5.5)
    s += texte(*R.p(1.0, 0.45), "∇f = 0 (intérieur)", "c-ok", 12, gras=True)
    s += texte(*R.p(1.6, -0.25), "y = 0 : f(x, 0)", "c-neg", 12, "start")
    s += texte(*R.p(-0.35, 1.6), "x = 0", "c-pos", 12, "end")
    s += texte(*R.p(2.15, 1.75), "x/4 + y/3 = 1 : substituer y", "c-acc", 12, "start")
    s += texte(440, 50, "Domaine fermé borné", "", 14, "start", gras=True)
    s += texte(440, 76, "1. Intérieur : ∇f = 0", "c-ok", 13, "start")
    s += texte(440, 98, "2. Chaque bord : 1 variable", "c-acc", 13, "start")
    s += texte(440, 120, "   (cercle : Lagrange ou cos t, sin t)", "c-mut", 12, "start")
    s += texte(440, 142, "3. Les coins", "c-warn", 13, "start")
    s += texte(440, 164, "4. Tableau des valeurs :", "", 13, "start", gras=True)
    s += texte(440, 184, "   plus grande = max global", "c-mut", 13, "start")
    s += texte(440, 204, "   plus petite = min global", "c-mut", 13, "start")
    s += texte(440, 236, "Existence : f continue sur un", "c-mut", 12, "start")
    s += texte(440, 254, "compact (Weierstrass)", "c-mut", 12, "start")
    figure("compact", 680, 290, "Extrema sur un triangle : intérieur, bords et coins", s,
           "Sur un domaine fermé et borné, le max et le min globaux existent ; ils sont forcément parmi : points critiques intérieurs, "
           "extrema sur chaque bord, coins. Si $f$ est **affine** et le domaine un polygone : seuls les **sommets** comptent.")


if __name__ == "__main__":
    for g in (domaine, limite, gradient, fubini, polaires, extrema, lagrange, compact):
        g()
    print("Schémas écrits dans", SORTIE)
