"""Hook MkDocs : génère automatiquement les index et versions Markdown pour les IA.

À chaque `mkdocs build`, ce script écrit dans le dossier du site généré (`site/`) :
  - `/llms.txt`                : index général du site (matières par semestre, fiches, agenda)
  - `/<matiere>/llms.txt`      : fiche et plan détaillé d'une matière (évaluations, sections, pages)
  - `/<matiere>/llms-full.txt` : tout le contenu texte de la matière en un seul fichier
  - `/<chemin>/<page>.md`      : version Markdown nettoyée de chaque page publique
  - `/agenda/llms.txt`         : agenda lisible (évaluations à venir, séances semaine par semaine)

Rien n'est commité dans `docs/` ni maintenu à la main : tout est recalculé à chaque
publication. Les pages protégées par le coffre chiffré (`class="coffre"`) sont exclues.
"""

from __future__ import annotations

import json
import logging
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin
from zoneinfo import ZoneInfo

log = logging.getLogger("mkdocs.hooks.llms")

PARIS = ZoneInfo("Europe/Paris")
EVALUATIONS = {"CE", "DE"}

JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
JOURS_COURTS = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
MOIS = [
    "", "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre",
]
MOIS_COURTS = [
    "", "janv.", "févr.", "mars", "avr.", "mai", "juin",
    "juil.", "août", "sept.", "oct.", "nov.", "déc.",
]

# État capturé pendant le build
NAV: Any = None
FILES: Any = None
PAGES: dict[str, str] = {}
PAGE_OBJS: dict[str, Any] = {}
COFFRE: set[str] = set()

RE_MODULE = re.compile(r'data-module="([^"]+)"')
RE_COURSE_INDEX = re.compile(r"^([^/]+)/([^/]+)/index\.md$")
RE_PAPIER = re.compile(
    r"^([ \t]*)<!-- papier: (.*?) -->\n.*?^[ \t]*<!-- /papier -->[ \t]*\n?",
    re.M | re.S,
)
RE_PAPIER_IMG = re.compile(r"!\[[^\]]*\]\([^)]+\.(?:jpg|webp|png)\)", re.I)
RE_PAPIER_BRUT = re.compile(
    r"(?:^[ \t]*\[!\[[^\]]*\]\([^)]*papier/[^)]+\.(?:jpg|webp|png)\)(?:\{[^}\n]*\})?\]\([^)]*papier/[^)]+\.(?:jpg|webp|png)\)[ \t]*\n"
    r"(?:[ \t]*<p class=\"papier-legende\">.*?</p>[ \t]*\n)?"
    r"[ \t]*\n?)+",
    re.M | re.I,
)
RE_SNIPPET = re.compile(r'^([ \t]*)--8<--\s+"[^"]*"[ \t]*$', re.M)
RE_EMPTY_DIV = re.compile(r'^[ \t]*<div\s+class="[^"]*"[^>]*>\s*</div>[ \t]*\n?', re.M)
RE_MD_DIV_OPEN = re.compile(r"^[ \t]*<div\b[^>]*\bmarkdown\b[^>]*>[ \t]*\n?", re.M)
RE_DIV_CLOSE = re.compile(r"^[ \t]*</div>[ \t]*\n?", re.M)
RE_ICONS = re.compile(r":(?:material|octicons|fontawesome|simple)-[a-z0-9-]+:")
RE_ATTR_CLASS_ID = re.compile(r"\{\s*[.#][^}\n]*\}")
RE_ATTR_LINK = re.compile(r"\{[^}\n]*(?:target=|loading=)[^}\n]*\}")
RE_REL_LINK = re.compile(r"(\]\()([^)\s]+)")
RE_MD_LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")


# --------------------------------------------------------------------------- #
# Formatage des dates (heure de Paris, sans dépendre de la locale système)
# --------------------------------------------------------------------------- #

def parse_iso_utc(valeur: str) -> datetime | None:
    if not valeur:
        return None
    try:
        texte = valeur.strip()
        if texte.endswith("Z"):
            texte = texte[:-1] + "+00:00"
        dt = datetime.fromisoformat(texte)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(PARIS)
    except ValueError:
        return None


def format_date_longue(dt: datetime) -> str:
    return f"{JOURS[dt.weekday()]} {dt.day} {MOIS[dt.month]} {dt.year}"


def format_date_courte(dt: datetime) -> str:
    return f"{JOURS_COURTS[dt.weekday()]} {dt.day} {MOIS_COURTS[dt.month]}"


def format_heure(dt: datetime) -> str:
    return f"{dt.hour:02d} h {dt.minute:02d}"


def format_date_heure(dt: datetime) -> str:
    return f"{format_date_longue(dt)} à {format_heure(dt)}"


# --------------------------------------------------------------------------- #
# Nettoyage Markdown et extraction de description
# --------------------------------------------------------------------------- #

def _remplacer_papier(match: re.Match[str]) -> str:
    retrait = match.group(1)
    champs = [c.strip() for c in match.group(2).split("|")]
    label = champs[1] if len(champs) > 1 and champs[1] else (champs[0] if champs else "support")
    nb = len(RE_PAPIER_IMG.findall(match.group(0)))
    if nb == 1:
        return f"{retrait}_(Version papier : 1 page/diapo scannée du support « {label} », visible sur la page web.)_\n"
    return f"{retrait}_(Version papier : {nb} pages/diapos scannées du support « {label} », visibles sur la page web.)_\n"


def _remplacer_papier_brut(match: re.Match[str]) -> str:
    bloc = match.group(0)
    premiere = bloc.splitlines()[0]
    retrait = premiere[: len(premiere) - len(premiere.lstrip(" \t"))]
    nb = len(RE_PAPIER_IMG.findall(bloc))
    if nb == 1:
        return f"{retrait}_(Version papier : 1 page/diapo scannée, visible sur la page web.)_\n\n"
    return f"{retrait}_(Version papier : {nb} pages/diapos scannées, visibles sur la page web.)_\n\n"


def nettoyer(md: str) -> str:
    """Nettoie une page Markdown pour la lecture par une IA (garde le LaTeX)."""
    texte = RE_PAPIER.sub(_remplacer_papier, md)
    texte = RE_PAPIER_BRUT.sub(_remplacer_papier_brut, texte)
    texte = RE_SNIPPET.sub(r"\1_(schéma, voir la page web)_", texte)
    texte = RE_EMPTY_DIV.sub("", texte)
    texte = RE_MD_DIV_OPEN.sub("", texte)
    texte = RE_DIV_CLOSE.sub("", texte)
    texte = RE_ICONS.sub("", texte)
    texte = RE_ATTR_CLASS_ID.sub("", texte)
    texte = RE_ATTR_LINK.sub("", texte)
    texte = re.sub(r"\n{3,}", "\n\n", texte)
    return texte.strip() + "\n"


def _nettoyer_inline(texte: str) -> str:
    t = RE_ICONS.sub("", texte)
    t = RE_ATTR_CLASS_ID.sub("", t)
    t = RE_ATTR_LINK.sub("", t)
    t = RE_MD_LINK.sub(r"\1", t)
    t = re.sub(r"[*_`]+", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def _est_ligne_bloc(ligne_strip: str) -> bool:
    prefixes = ("#", "===", "!!!", "???", "<", "|", "- ", "* ", ">", "`", "$$", "[!", "---", "<!--", "[:")
    return any(ligne_strip.startswith(p) for p in prefixes)


def description_page(page: Any, md: str) -> str:
    meta = getattr(page, "meta", None) or {}
    if meta.get("description"):
        return str(meta["description"]).strip()

    lignes_para: list[str] = []
    for ligne in md.splitlines():
        s = ligne.strip()
        if not s:
            if lignes_para:
                break
            continue
        if _est_ligne_bloc(s):
            if lignes_para:
                break
            continue
        lignes_para.append(s)

    if not lignes_para:
        return ""
    resume = _nettoyer_inline(" ".join(lignes_para))
    if len(resume) > 180:
        coupe = resume[:179].rsplit(" ", 1)[0].rstrip(" ,;:.")
        resume = (coupe or resume[:179]) + "…"
    return resume


def reecrire_liens_relatifs(texte: str, base_url: str) -> str:
    def _rempl(match: re.Match[str]) -> str:
        prefixe, cible = match.group(1), match.group(2)
        if cible.startswith(("http://", "https://", "#", "mailto:", "/", "data:")):
            return match.group(0)
        return prefixe + urljoin(base_url, cible)

    return RE_REL_LINK.sub(_rempl, texte)


# --------------------------------------------------------------------------- #
# Hooks MkDocs
# --------------------------------------------------------------------------- #

def on_nav(nav: Any, config: Any, files: Any, **kwargs: Any) -> Any:
    global NAV, FILES
    NAV = nav
    FILES = files
    PAGES.clear()
    PAGE_OBJS.clear()
    COFFRE.clear()
    return nav


def on_page_markdown(markdown: str, page: Any, config: Any, files: Any, **kwargs: Any) -> str:
    uri = page.file.src_uri
    PAGES[uri] = markdown
    PAGE_OBJS[uri] = page
    exclu = 'class="coffre"' in markdown
    if exclu:
        COFFRE.add(uri)
    page.meta["llms_md"] = not exclu
    return markdown


# --------------------------------------------------------------------------- #
# Découverte des matières et de la navigation
# --------------------------------------------------------------------------- #

def _aplatir_pages(item: Any) -> list[Any]:
    """Renvoie toutes les pages publiques descendantes d'un élément de nav."""
    if getattr(item, "is_page", False):
        uri = item.file.src_uri
        return [] if uri in COFFRE else [item]
    if getattr(item, "is_section", False):
        pages: list[Any] = []
        for enfant in item.children:
            pages.extend(_aplatir_pages(enfant))
        return pages
    return []


def _trouver_section_matiere(
    items: list[Any],
    target_uri: str,
    cat_title: str | None = None,
) -> tuple[Any, str | None] | None:
    for item in items:
        if getattr(item, "is_section", False):
            top_title = cat_title or item.title
            for enfant in item.children:
                if getattr(enfant, "is_page", False) and enfant.file.src_uri == target_uri:
                    return item, top_title
            trouve = _trouver_section_matiere(item.children, target_uri, top_title)
            if trouve is not None:
                return trouve
    return None


def _decouvrir_matieres() -> list[dict[str, Any]]:
    """Découvre toutes les matières dans l'ordre de la navigation."""
    candidats: dict[str, dict[str, Any]] = {}
    for uri, md in PAGES.items():
        if uri in COFFRE:
            continue
        m_path = RE_COURSE_INDEX.match(uri)
        if not m_path:
            continue
        m_mod = RE_MODULE.search(md)
        if not m_mod:
            continue
        cat_slug, course_slug = m_path.group(1), m_path.group(2)
        code = m_mod.group(1).strip()
        semestre = code[2] if len(code) >= 3 and code[2] in ("3", "4") else ""
        page = PAGE_OBJS[uri]
        candidats[uri] = {
            "uri": uri,
            "dir": f"{cat_slug}/{course_slug}",
            "cat_slug": cat_slug,
            "cat_title": cat_slug,
            "slug": course_slug,
            "code": code,
            "semestre": semestre,
            "title": page.title or course_slug,
            "description": description_page(page, md),
            "page": page,
            "sections": [],
            "fiches": [],
        }

    # Ordre de la navigation
    ordonnes: list[dict[str, Any]] = []
    vus: set[str] = set()

    def _parcourir(items: list[Any], cat_title: str | None = None) -> None:
        for item in items:
            if getattr(item, "is_page", False):
                uri = item.file.src_uri
                if uri in candidats and uri not in vus:
                    c = candidats[uri]
                    if cat_title:
                        c["cat_title"] = cat_title
                    ordonnes.append(c)
                    vus.add(uri)
            elif getattr(item, "is_section", False):
                _parcourir(item.children, cat_title or item.title)

    if NAV is not None:
        _parcourir(NAV.items)

    for uri in sorted(candidats):
        if uri not in vus:
            ordonnes.append(candidats[uri])

    # Sections de chaque matière
    for c in ordonnes:
        nav_section = None
        if NAV is not None:
            trouve = _trouver_section_matiere(NAV.items, c["uri"])
            if trouve is not None:
                nav_section, cat_t = trouve
                if cat_t:
                    c["cat_title"] = cat_t

        sections: list[tuple[str, list[Any]]] = []
        vues_pages: set[str] = set()

        if nav_section is not None:
            direct_pages: list[Any] = []
            for enfant in nav_section.children:
                if getattr(enfant, "is_page", False):
                    if enfant.file.src_uri not in COFFRE:
                        direct_pages.append(enfant)
                        vues_pages.add(enfant.file.src_uri)
                elif getattr(enfant, "is_section", False):
                    pages_sec = _aplatir_pages(enfant)
                    if pages_sec:
                        sections.append((enfant.title, pages_sec))
                        for p in pages_sec:
                            vues_pages.add(p.file.src_uri)
            if direct_pages:
                sections.insert(0, ("Présentation", direct_pages))
        else:
            sections.append(("Présentation", [c["page"]]))
            vues_pages.add(c["uri"])

        # Pages présentes dans docs/<matiere>/ mais absentes de la nav (ex. .pages oublié)
        prefixe = c["dir"] + "/"
        orphelines: list[Any] = []
        for uri in sorted(PAGE_OBJS):
            if uri.startswith(prefixe) and uri not in vues_pages and uri not in COFFRE:
                orphelines.append(PAGE_OBJS[uri])
        if orphelines:
            sections.append(("Autres pages", orphelines))

        c["sections"] = sections

        # Fiches de la matière (section fiches/, hors index.md)
        fiches_prefixe = c["dir"] + "/fiches/"
        fiches: list[Any] = []
        for _, pages_sec in sections:
            for p in pages_sec:
                u = p.file.src_uri
                if u.startswith(fiches_prefixe) and not u.endswith("/index.md"):
                    fiches.append(p)
        c["fiches"] = fiches

    return ordonnes


# --------------------------------------------------------------------------- #
# Lecture de l'agenda
# --------------------------------------------------------------------------- #

def _charger_calendrier(docs_dir: Path) -> dict[str, Any] | None:
    chemin = docs_dir / "data" / "calendrier.json"
    if not chemin.exists():
        log.info("llms: %s introuvable, agenda ignoré", chemin)
        return None
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except Exception as exc:
        log.info("llms: impossible de lire %s (%s)", chemin, exc)
        return None


def _seances_parsees(cal: dict[str, Any]) -> list[dict[str, Any]]:
    resultat: list[dict[str, Any]] = []
    for s in cal.get("seances", []):
        debut = parse_iso_utc(s.get("debut", ""))
        if debut is None:
            continue
        fin = parse_iso_utc(s.get("fin", "")) or debut
        resultat.append({**s, "_debut": debut, "_fin": fin})
    resultat.sort(key=lambda x: (x["_debut"], x.get("module", "")))
    return resultat


# --------------------------------------------------------------------------- #
# Génération des fichiers
# --------------------------------------------------------------------------- #

def _ecrire(chemin: Path, contenu: str) -> None:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(contenu, encoding="utf-8")


def _generer_copies_md(site_dir: Path, site_url: str) -> int:
    nb = 0
    for uri, page in PAGE_OBJS.items():
        if uri in COFFRE:
            continue
        try:
            md = PAGES.get(uri, "")
            titre = page.title or Path(uri).stem
            html_url = urljoin(site_url, page.url)
            contenu = (
                f"# {titre}\n\n"
                f"> Page web : {html_url} · Site : Révisions EFREI — P2-PLUS · Index : {site_url}llms.txt\n\n"
                + nettoyer(md)
            )
            _ecrire(site_dir / uri, contenu)
            nb += 1
        except Exception as exc:
            log.info("llms: erreur copie Markdown pour %s (%s)", uri, exc)
    return nb


def _generer_matiere(
    c: dict[str, Any],
    site_dir: Path,
    site_url: str,
    seances_par_module: dict[str, list[dict[str, Any]]],
    maintenant: datetime,
) -> None:
    course_dir_url = f"{site_url}{c['dir']}/"
    html_url = urljoin(site_url, c["page"].url)
    date_gen = format_date_longue(maintenant)

    # ---- <matiere>/llms.txt ----
    lignes: list[str] = [
        f"# {c['title']} ({c['code']})",
        "",
        f"> Semestre {c['semestre'] or '?'} · {c['cat_title']}"
        + (f" · {c['description']}" if c["description"] else ""),
        "",
        f"Index de la matière sur le site de révisions P2-PLUS (EFREI), généré automatiquement le {date_gen}.",
        f"Chaque lien mène à la version Markdown de la page. Tout le contenu de la matière en un seul fichier : {course_dir_url}llms-full.txt",
        f"Page web : {html_url} · Index général : {site_url}llms.txt · Agenda : {site_url}agenda/llms.txt",
        "",
        "## Évaluations",
        "",
    ]

    seances_mod = seances_par_module.get(c["code"], [])
    evals = [s for s in seances_mod if s.get("type") in EVALUATIONS]
    if evals:
        for ev in evals:
            debut, fin = ev["_debut"], ev["_fin"]
            sup = f" · Supports : {ev['supports']}" if ev.get("supports") else ""
            passee = " (passée)" if fin < maintenant else ""
            lignes.append(
                f"- {ev['type']} — {format_date_longue(debut)}, {format_heure(debut)} – {format_heure(fin)} (heure de Paris){sup}{passee}"
            )
    else:
        lignes.append("Aucune évaluation dans l'agenda.")

    restantes = [s for s in seances_mod if s["_fin"] >= maintenant]
    resume_seances = f"Séances : {len(seances_mod)} au total, {len(restantes)} restantes au {date_gen}."
    if restantes:
        proch = restantes[0]
        resume_seances += f" Prochaine : {format_date_heure(proch['_debut'])} ({proch.get('type', 'séance')})."
    lignes.extend(["", resume_seances, ""])

    toutes_pages: list[Any] = []
    for nom_section, pages_sec in c["sections"]:
        if not pages_sec:
            continue
        lignes.append(f"## {nom_section}")
        lignes.append("")
        for p in pages_sec:
            toutes_pages.append(p)
            md_url = f"{site_url}{p.file.src_uri}"
            desc = description_page(p, PAGES.get(p.file.src_uri, ""))
            lignes.append(f"- [{p.title}]({md_url})" + (f": {desc}" if desc else ""))
        lignes.append("")

    lignes.extend([
        "## Optional",
        "",
        f"- [Contenu complet de la matière]({course_dir_url}llms-full.txt): toutes les pages en un seul fichier",
        "",
    ])
    _ecrire(site_dir / c["dir"] / "llms.txt", "\n".join(lignes))

    # ---- <matiere>/llms-full.txt ----
    full_entete = "\n".join([
        f"# {c['title']} ({c['code']}) — Contenu complet",
        "",
        f"> Semestre {c['semestre'] or '?'} · {c['cat_title']}"
        + (f" · {c['description']}" if c["description"] else ""),
        "",
        f"Généré automatiquement le {date_gen} · Index de la matière : {course_dir_url}llms.txt · Page web : {html_url}",
    ])
    full_blocs: list[str] = [full_entete]
    for p in toutes_pages:
        uri = p.file.src_uri
        md_url = f"{site_url}{uri}"
        p_html_url = urljoin(site_url, p.url)
        corps = nettoyer(PAGES.get(uri, ""))
        corps = reecrire_liens_relatifs(corps, md_url)
        full_blocs.append(
            f"\n\n---\n\n# {p.title}\nPage web : {p_html_url} · Markdown : {md_url}\n\n{corps.rstrip()}"
        )
    _ecrire(site_dir / c["dir"] / "llms-full.txt", "".join(full_blocs) + "\n")


def _generer_llms_principal(
    matieres: list[dict[str, Any]],
    site_dir: Path,
    site_url: str,
    maintenant: datetime,
) -> None:
    date_gen = format_date_longue(maintenant)
    lignes: list[str] = [
        "# Révisions EFREI — P2-PLUS",
        "",
        "> Site de révisions de la promo P2-PLUS (EFREI) : notes de cours, TD corrigés, fiches de révision, annales et agenda des évaluations (semestres 3 et 4).",
        "",
        f"Mode d'emploi pour une IA : 1. trouve la matière ci-dessous et ouvre son index (llms.txt) ; 2. ouvre les pages .md utiles, ou llms-full.txt pour toute la matière ; 3. pour les dates (CE, DE, séances), ouvre l'agenda ; 4. réponds à partir de ces pages et cite leur adresse web. Compare les dates avec la date du jour. Généré automatiquement le {date_gen} à partir du site : toujours à jour.",
        "",
        "## Agenda",
        "",
        f"- [Agenda des évaluations et des séances]({site_url}agenda/llms.txt): CE, DE, supports autorisés, séances semaine par semaine",
        "",
    ]

    semestres = ["3", "4"]
    autres = [c for c in matieres if c["semestre"] not in semestres]
    groupes_sem = [(s, [c for c in matieres if c["semestre"] == s]) for s in semestres]
    if autres:
        groupes_sem.append(("", autres))

    for sem, liste_sem in groupes_sem:
        if not liste_sem:
            continue
        lignes.append(f"## Semestre {sem}" if sem else "## Autres matières")
        lignes.append("")

        # Regrouper par catégorie dans l'ordre d'apparition
        cats: list[tuple[str, list[dict[str, Any]]]] = []
        cats_map: dict[str, list[dict[str, Any]]] = {}
        for c in liste_sem:
            if c["cat_title"] not in cats_map:
                cats_map[c["cat_title"]] = []
                cats.append((c["cat_title"], cats_map[c["cat_title"]]))
            cats_map[c["cat_title"]].append(c)

        for cat_title, liste_cat in cats:
            lignes.append(f"### {cat_title}")
            lignes.append("")
            for c in liste_cat:
                llms_url = f"{site_url}{c['dir']}/llms.txt"
                full_url = f"{site_url}{c['dir']}/llms-full.txt"
                fiches_str = ""
                if c["fiches"]:
                    liens_f = ", ".join(
                        f"[{p.title}]({site_url}{p.file.src_uri})" for p in c["fiches"]
                    )
                    fiches_str = f" — Fiches : {liens_f}"
                desc = c["description"] or f"Cours, TD et fiches de {c['title']}"
                lignes.append(
                    f"- [{c['title']} ({c['code']})]({llms_url}): {desc}{fiches_str} — [tout le contenu]({full_url})"
                )
            lignes.append("")

    lignes.extend([
        "## Optional",
        "",
        f"- [Utiliser le site avec une IA]({site_url}ia/): mode d'emploi pour Gemini, Claude, ChatGPT et NotebookLM",
        "",
    ])
    _ecrire(site_dir / "llms.txt", "\n".join(lignes))


def _generer_agenda(
    cal: dict[str, Any] | None,
    matieres_par_code: dict[str, dict[str, Any]],
    site_dir: Path,
    site_url: str,
    maintenant: datetime,
) -> None:
    date_gen = format_date_longue(maintenant)
    cible = site_dir / "agenda" / "llms.txt"

    if not cal:
        _ecrire(
            cible,
            f"# Agenda — Révisions EFREI P2-PLUS\n\nGénéré le {date_gen}.\n\nL'agenda est indisponible pour le moment.\n",
        )
        return

    maj_dt = parse_iso_utc(cal.get("maj", ""))
    maj_txt = format_date_heure(maj_dt) if maj_dt else "date inconnue"
    seances = _seances_parsees(cal)
    modules_cal = cal.get("modules", {})

    def _lien_matiere(code: str) -> str:
        if code in matieres_par_code:
            return f"{site_url}{matieres_par_code[code]['dir']}/llms.txt"
        page = (modules_cal.get(code) or {}).get("page", "")
        if page:
            return f"{site_url}{page.rstrip('/')}/llms.txt"
        return ""

    lignes: list[str] = [
        "# Agenda — Révisions EFREI P2-PLUS",
        "",
        f"> Généré le {date_gen} · Données de l'emploi du temps mises à jour le {maj_txt} (heure de Paris).",
        "",
        f"Toutes les heures sont en heure de Paris ; l'emploi du temps officiel Efrei fait foi ; compare toujours ces dates avec la date du jour. Index général : {site_url}llms.txt",
        "",
        "## Évaluations à venir",
        "",
    ]

    evals_avenir = [s for s in seances if s.get("type") in EVALUATIONS and s["_fin"] >= maintenant]
    evals_passees = [s for s in seances if s.get("type") in EVALUATIONS and s["_fin"] < maintenant]

    if evals_avenir:
        for ev in evals_avenir:
            debut, fin = ev["_debut"], ev["_fin"]
            code = ev.get("module", "")
            titre = ev.get("titre", code)
            sup = f" · Supports : {ev['supports']}" if ev.get("supports") else ""
            lien = _lien_matiere(code)
            lien_txt = f" · [Index {code}]({lien})" if lien else ""
            lignes.append(
                f"- **{ev['type']}** — {format_date_longue(debut)}, {format_heure(debut)} – {format_heure(fin)} · {code} {titre}{sup}{lien_txt}"
            )
    else:
        lignes.append("Aucune évaluation à venir dans l'agenda.")

    # Séances semaine par semaine à partir du lundi de la semaine en cours
    lundi_courant = (maintenant - timedelta(days=maintenant.weekday())).replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    seances_semaines = [s for s in seances if s["_debut"] >= lundi_courant]

    lignes.extend(["", "## Séances semaine par semaine", ""])
    if seances_semaines:
        semaine_prec: datetime | None = None
        for s in seances_semaines:
            debut, fin = s["_debut"], s["_fin"]
            lundi = (debut - timedelta(days=debut.weekday())).replace(
                hour=0, minute=0, second=0, microsecond=0
            )
            if lundi != semaine_prec:
                if semaine_prec is not None:
                    lignes.append("")
                lignes.append(f"### Semaine du {format_date_longue(lundi)}")
                lignes.append("")
                semaine_prec = lundi
            code = s.get("module", "")
            titre = s.get("titre", code)
            typ = s.get("type", "")
            sup = f" · Supports : {s['supports']}" if s.get("supports") else ""
            lignes.append(
                f"- {format_date_courte(debut)} {format_heure(debut)} – {format_heure(fin)} · {code} {titre} · {typ}{sup}"
            )
    else:
        lignes.append("Aucune séance programmée à partir de cette semaine.")

    # Par matière
    lignes.extend(["", "## Par matière", ""])
    seances_par_mod: dict[str, list[dict[str, Any]]] = {}
    for s in seances:
        seances_par_mod.setdefault(s.get("module", ""), []).append(s)

    codes_ordonnes = list(modules_cal.keys())
    for code in matieres_par_code:
        if code not in codes_ordonnes:
            codes_ordonnes.append(code)

    for code in codes_ordonnes:
        info = modules_cal.get(code) or {}
        titre = info.get("titre") or (matieres_par_code[code]["title"] if code in matieres_par_code else code)
        liste_m = seances_par_mod.get(code, [])
        rest = [s for s in liste_m if s["_fin"] >= maintenant]
        evals_m = [s for s in rest if s.get("type") in EVALUATIONS]
        proch_ev = (
            f"prochaine évaluation : {evals_m[0]['type']} le {format_date_longue(evals_m[0]['_debut'])}"
            if evals_m
            else "aucune évaluation à venir"
        )
        lien = _lien_matiere(code)
        nom_aff = f"[{code} — {titre}]({lien})" if lien else f"{code} — {titre}"
        lignes.append(f"- {nom_aff} : {len(rest)} séance(s) restante(s) · {proch_ev}")

    # Évaluations passées
    lignes.extend(["", "## Évaluations passées", ""])
    if evals_passees:
        for ev in evals_passees:
            debut = ev["_debut"]
            code = ev.get("module", "")
            titre = ev.get("titre", code)
            lignes.append(f"- {ev['type']} — {format_date_longue(debut)} · {code} {titre}")
    else:
        lignes.append("Aucune évaluation passée enregistrée.")

    lignes.append("")
    _ecrire(cible, "\n".join(lignes))


def on_post_build(config: Any, **kwargs: Any) -> None:
    site_dir = Path(config["site_dir"])
    docs_dir = Path(config["docs_dir"])
    site_url = (config.get("site_url") or "https://yarushimow.github.io/P2-PLUS/").rstrip("/") + "/"
    maintenant = datetime.now(PARIS)

    cal = _charger_calendrier(docs_dir)
    seances_par_module: dict[str, list[dict[str, Any]]] = {}
    if cal:
        for s in _seances_parsees(cal):
            seances_par_module.setdefault(s.get("module", ""), []).append(s)

    matieres = _decouvrir_matieres()
    matieres_par_code = {c["code"]: c for c in matieres}

    nb_md = _generer_copies_md(site_dir, site_url)

    for c in matieres:
        try:
            _generer_matiere(c, site_dir, site_url, seances_par_module, maintenant)
        except Exception as exc:
            log.info("llms: erreur génération matière %s (%s)", c["code"], exc)

    try:
        _generer_llms_principal(matieres, site_dir, site_url, maintenant)
    except Exception as exc:
        log.info("llms: erreur génération llms.txt (%s)", exc)

    try:
        _generer_agenda(cal, matieres_par_code, site_dir, site_url, maintenant)
    except Exception as exc:
        log.info("llms: erreur génération agenda/llms.txt (%s)", exc)

    log.info(
        "llms: généré llms.txt (%d matières), %d pages .md et agenda/llms.txt",
        len(matieres),
        nb_md,
    )
