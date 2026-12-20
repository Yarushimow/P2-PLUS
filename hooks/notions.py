"""Index des notions pour la recherche instantanée (Ctrl+K, javascripts/notions.js).

À chaque build, chaque encadré « definition », « theoreme », « methode » et « piege »
des pages publiques reçoit une ancre (id="notion-<n>") et est recopié dans
`site/data/notions.json` avec : type, titre, section (titre h2/h3 qui précède),
page, matière (« Nom (CODE) ») et contenu HTML (liens et images en chemins absolus,
formules laissées en \\( … \\) pour MathJax).

Les pages du coffre chiffré (`class="coffre"`) ne sont pas indexées.
Fichier généré : ne jamais l'éditer à la main.
"""

from __future__ import annotations

import html as html_lib
import json
import logging
import re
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
    return "".join(morceaux)


def on_post_build(config: Any, **kwargs: Any) -> None:
    sortie = Path(config["site_dir"]) / "data" / "notions.json"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(json.dumps(NOTIONS, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    log.info("notions : %d encadrés indexés dans data/notions.json", len(NOTIONS))
