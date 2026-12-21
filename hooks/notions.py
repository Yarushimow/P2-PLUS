"""Index des notions pour la recherche instantanée (Ctrl+K, javascripts/notions.js).

À chaque build, chaque encadré « definition », « theoreme », « methode » et « piege »
des pages publiques reçoit une ancre (id="notion-<n>") et est recopié dans
`site/data/notions.json` avec : type, titre, section (titre h2/h3 qui précède),
page, matière (« Nom (CODE) ») et contenu HTML (liens et images en chemins absolus,
formules laissées en \\( … \\) pour MathJax).

Chaque section (titre h2 ou h3 et son contenu jusqu'au titre suivant) est aussi
indexée, type « section » : on retrouve ainsi ce qui n'est pas dans un encadré
(exercices de TD, formules du texte…). Pour garder l'index léger, une section n'y
apporte que ses mots (« x » : mots distincts, normalisés comme dans notions.js) ;
son aperçu est lu dans la page elle-même au moment de l'afficher.

Les pages du coffre chiffré (`class="coffre"`) ne sont pas indexées.
Fichier généré : ne jamais l'éditer à la main.
"""

from __future__ import annotations

import html as html_lib
import json
import logging
import re
import unicodedata
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlparse

log = logging.getLogger("mkdocs.hooks.notions")

TYPES = ("definition", "theoreme", "methode", "piege")
DEBUT = re.compile(r'<div class="admonition (' + "|".join(TYPES) + r')">')
DIV = re.compile(r"<div\b|</div>")
TITRE_SECTION = re.compile(r"<h([23])\b[^>]*>(.*?)</h\1>", re.S)
TITRE_ENCADRE = re.compile(r'^\s*<p class="admonition-title">(.*?)</p>\s*', re.S)
LIEN = re.compile(r'\b(href|src)="([^"]+)"')
CODE_MATIERE = re.compile(r"\(([A-Z]{2}\d{3}[A-Z]?)\)\s*$")

BALISE = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>")
VIDES = {"br", "hr", "img", "input", "meta", "link", "source", "wbr", "col", "area", "embed", "track", "param"}
LIMITE_MOTS_SECTION = 2500  # caractères de mots distincts gardés par section

NOTIONS: list[dict[str, Any]] = []


def _texte(fragment: str) -> str:
    """HTML → texte (balises et lien « ¶ » retirés)."""
    fragment = re.sub(r'<a class="headerlink"[^>]*>.*?</a>', "", fragment, flags=re.S)
    return html_lib.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def _fin_bloc(contenu: str, debut: int) -> int:
    """Position juste après le </div> qui ferme le <div> ouvert en `debut`."""
    profondeur = 0
    for m in DIV.finditer(contenu, debut):
        profondeur += 1 if m.group(0) == "<div" else -1
        if profondeur == 0:
            return m.end()
    return -1


def _fin_section(html: str, debut: int) -> int:
    """Fin du contenu qui suit un titre : titre h1-h3 suivant au même niveau
    d'imbrication, ou fermeture du bloc qui contient le titre (onglet…)."""
    profondeur = 0
    for m in BALISE.finditer(html, debut):
        fermante, nom, auto = m.group(1), m.group(2).lower(), m.group(3)
        if not fermante and profondeur == 0 and nom in ("h1", "h2", "h3"):
            return m.start()
        if nom in VIDES or auto:
            continue
        profondeur += -1 if fermante else 1
        if profondeur < 0:
            return m.start()
    return len(html)


def _mots(texte: str) -> str:
    """Mots distincts (≥ 2 lettres), normalisés comme normaliser() de notions.js."""
    texte = unicodedata.normalize("NFD", texte.lower())
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = re.sub(r"\\[a-z]+|[\\{}()\[\]^_$]", " ", texte)
    texte = re.sub(r"[^a-z0-9+\-=<>'’]+", " ", texte)
    vus: dict[str, None] = {}
    for mot in texte.split():
        if len(mot) >= 2:
            vus.setdefault(mot, None)
    return " ".join(vus)[:LIMITE_MOTS_SECTION].rsplit(" ", 1)[0]


def _matiere(page: Any) -> str:
    for parent in page.ancestors:
        titre = getattr(parent, "title", "") or ""
        if CODE_MATIERE.search(titre):
            return titre.strip()
    return ""


def on_config(config: Any, **kwargs: Any) -> Any:
    NOTIONS.clear()
    return config


def on_page_content(html: str, page: Any, config: Any, files: Any, **kwargs: Any) -> str:
    if 'class="coffre"' in html or not page.file.src_uri.endswith(".md"):
        return html

    base = urlparse(config.get("site_url") or "/").path.rstrip("/") + "/"
    url_page = base + page.url
    matiere = _matiere(page)
    sections = [(m.start(), _texte(m.group(2))) for m in TITRE_SECTION.finditer(html)]

    def absolu(m: re.Match[str]) -> str:
        cible = m.group(2)
        if re.match(r"^(?:[a-z]+:|//|/)", cible):
            return m.group(0)
        if cible.startswith("#"):
            return f'{m.group(1)}="{url_page}{cible}"'
        return f'{m.group(1)}="{urljoin(url_page, cible)}"'

    morceaux: list[str] = []
    curseur = 0
    fin_precedent = 0
    rang = 0
    for m in DEBUT.finditer(html):
        if m.start() < fin_precedent:  # encadré imbriqué dans un encadré déjà indexé
            continue
        fin = _fin_bloc(html, m.start())
        if fin < 0:
            continue
        fin_precedent = fin
        rang += 1
        ancre = f"notion-{rang}"
        interieur = html[m.end():fin - len("</div>")]
        titre_m = TITRE_ENCADRE.match(interieur)
        titre_html = titre_m.group(1) if titre_m else ""
        corps = interieur[titre_m.end():] if titre_m else interieur
        section = next((t for pos, t in reversed(sections) if pos < m.start()), "")
        NOTIONS.append({
            "t": m.group(1),
            "ti": LIEN.sub(absolu, titre_html).strip(),
            "s": section,
            "p": page.title or "",
            "m": matiere,
            "u": f"{url_page}#{ancre}",
            "c": LIEN.sub(absolu, corps).strip(),
        })
        morceaux.append(html[curseur:m.start()])
        morceaux.append(f'<div class="admonition {m.group(1)}" id="{ancre}">')
        curseur = m.end()
    morceaux.append(html[curseur:])

    # Sections : titres h2 / h3 qui ont une ancre. Pas sur l'accueil ni les pages
    # générales (catégories, agenda…) : seulement dans les matières.
    if page.file.src_uri.count("/") < 2:
        return "".join(morceaux)
    parent_h2 = ""
    for m in re.finditer(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', html, re.S):
        niveau, ancre, titre_html = m.group(1), m.group(2), m.group(3)
        titre_html = re.sub(r'<a class="headerlink"[^>]*>.*?</a>', "", titre_html, flags=re.S).strip()
        if niveau == "2":
            parent_h2 = _texte(titre_html)
        texte = _texte(html[m.end():_fin_section(html, m.end())])
        if len(texte.strip()) < 40:  # titre suivi d'un simple sous-titre : rien à montrer
            continue
        NOTIONS.append({
            "t": "section",
            "ti": LIEN.sub(absolu, titre_html),
            "s": parent_h2 if niveau == "3" else "",
            "p": page.title or "",
            "m": matiere,
            "u": f"{url_page}#{ancre}",
            "x": _mots(f"{_texte(titre_html)} {texte}"),
        })
    return "".join(morceaux)


def on_post_build(config: Any, **kwargs: Any) -> None:
    sortie = Path(config["site_dir"]) / "data" / "notions.json"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(json.dumps(NOTIONS, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    nb_sections = sum(1 for n in NOTIONS if n["t"] == "section")
    log.info("notions : %d encadrés et %d sections indexés dans data/notions.json",
             len(NOTIONS) - nb_sections, nb_sections)
