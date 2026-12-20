// Choix du semestre : un bouton S3 / S4 dans l'en-tête (et un sélecteur plus
// grand sur l'accueil et les pages de catégorie) n'affiche que les matières du
// semestre choisi et change le thème du site.
//
// - Le semestre est porté par <html data-semestre="3|4">, posé dès le <head>
//   par overrides/main.html (pas de clignotement au chargement).
// - Contenus : <div class="semestre-bloc" data-semestre-bloc="3|4" markdown>
//   sur l'accueil et les pages de catégorie ; le CSS masque l'autre semestre.
// - Menu de gauche : chaque matière reçoit data-semestre d'après son code
//   (« Probabilités (SM301P) » → 3) ; le CSS masque l'autre semestre.
// - Sur une page de matière, le site prend le semestre de la matière. Changer
//   de semestre depuis cette page renvoie à la page de la catégorie.
// - Choix mémorisé le temps de la visite (sessionStorage « semestre ») : à
//   chaque ouverture du site, on repart sur le semestre en cours (voir
//   extra.debut_s4 dans mkdocs.yml). Sans JavaScript, tout reste affiché.
(() => {
  const CLE = "semestre";
  const SEMESTRES = ["3", "4"];
  const racine = document.documentElement;

  const actuel = () => (SEMESTRES.includes(racine.dataset.semestre) ? racine.dataset.semestre : "4");
  function memoriser(s) {
    if (window.self !== window.top) return; // page affichée dans une note (notes.js)
    try { sessionStorage.setItem(CLE, s); } catch { /* stockage indisponible */ }
  }

  // Semestre d'un code de module : 3e caractère (SM301P → 3, TI404P → 4)
  const CODE = /\(([A-Z]{2}(\d)\d{2}[A-Z]?)\)\s*$/;

  // ---------- Menu de gauche ----------
  function marquerMenu() {
    document.querySelectorAll('.md-nav[data-md-level="1"] > .md-nav__list > .md-nav__item').forEach((item) => {
      if (item.dataset.semestre) return;
      const lien = item.querySelector(":scope > .md-nav__link, :scope > .md-nav__container > .md-nav__link:first-child");
      if (!lien) return;
      // menu.js remplace « Nom (CODE) » par un badge : on lit le badge s'il existe
      const badge = lien.querySelector(".nav-matiere__code");
      const texte = badge ? `(${badge.textContent.trim()})` : lien.textContent.trim();
      const m = texte.match(CODE);
      if (m && SEMESTRES.includes(m[2])) item.dataset.semestre = m[2];
    });
  }

  // Semestre de la page courante (page de matière), d'après le menu
  function semestreDeLaPage() {
    const item = document.querySelector(
      '.md-sidebar--primary .md-nav[data-md-level="1"] > .md-nav__list > .md-nav__item--active[data-semestre]');
    return item?.dataset.semestre || null;
  }

  // ---------- Boutons ----------
  function bouton(classe, s, texte) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = classe;
    b.dataset.s = s;
    b.textContent = texte;
    b.addEventListener("click", () => changer(s, true));
    return b;
  }

  function placerBoutonEntete() {
    if (document.querySelector(".semestre-bouton")) return;
    const palette = document.querySelector('.md-header__option[data-md-component="palette"]');
    if (!palette) return;
    const groupe = document.createElement("div");
    groupe.className = "md-header__option semestre-bouton";
    groupe.setAttribute("role", "group");
    groupe.setAttribute("aria-label", "Semestre affiché");
    for (const s of SEMESTRES) {
      const b = bouton("semestre-bouton__choix", s, `S${s}`);
      b.title = `Afficher le semestre ${s}`;
      groupe.append(b);
    }
    // Avant le bouton particules (s'il est déjà là) et le bouton clair / sombre
    (document.querySelector(".particules-bouton") || palette).before(groupe);
  }

  function placerSelecteurs() {
    document.querySelectorAll(".semestre-choix:not([data-pret])").forEach((zone) => {
      zone.dataset.pret = "1";
      zone.setAttribute("role", "group");
      zone.setAttribute("aria-label", "Semestre affiché");
      for (const s of SEMESTRES) zone.append(bouton("semestre-choix__bouton", s, `Semestre ${s}`));
    });
  }

  function majBoutons() {
    const s = actuel();
    document.querySelectorAll(".semestre-bouton__choix, .semestre-choix__bouton").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.s === s));
    });
  }

  // ---------- Changement ----------
  let minuteur = 0;
  function changer(s, parLeVisiteur) {
    if (!SEMESTRES.includes(s)) return;
    if (parLeVisiteur) memoriser(s);
    if (s !== actuel()) {
      // Fondu des couleurs, seulement pendant le changement
      racine.classList.add("semestre-transition");
      clearTimeout(minuteur);
      minuteur = setTimeout(() => racine.classList.remove("semestre-transition"), 500);
      racine.dataset.semestre = s;
    }
    majBoutons();

    // Page d'une matière de l'autre semestre : retour à la page de la catégorie
    const page = semestreDeLaPage();
    if (parLeVisiteur && page && page !== s) {
      const onglet = document.querySelector(".md-tabs__link--active");
      const lien = document.querySelector(
        '.md-sidebar--primary .md-nav--lifted > .md-nav__list > .md-nav__item--active > .md-nav__link[href], '
        + '.md-sidebar--primary .md-nav--lifted > .md-nav__list > .md-nav__item--active > .md-nav__container > .md-nav__link[href]');
      const cible = onglet?.href || lien?.href;
      if (cible) location.assign(cible);
    }
  }

  function initialiser() {
    marquerMenu();
    placerBoutonEntete();
    placerSelecteurs();
    // Navigation instantanée vers une page de matière : son semestre s'applique
    const page = semestreDeLaPage();
    if (page && page !== actuel()) changer(page, true);
    else if (page) memoriser(page);
    majBoutons();
  }

  if (typeof document$ !== "undefined") document$.subscribe(initialiser);
  else document.addEventListener("DOMContentLoaded", initialiser);
})();
