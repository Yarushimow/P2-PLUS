// Notes épinglées (« post-it ») : garder une page sous les yeux en naviguant.
//
// - Épingler : bouton punaise en haut de chaque page (overrides/partials/actions.html)
//   pour la page entière, et sur chaque diapo / page scannée de la « Version papier »
//   (img.papier) pour cette seule image.
// - La note apparaît en petit en bas à droite et reste affichée quand on change de
//   page. On la déplace par sa barre de titre, on la redimensionne par le coin en
//   haut à gauche, on la passe en plein écran (bouton ou double-clic sur la barre,
//   Échap pour en sortir) et la croix la retire.
// - La recherche Ctrl+K (notions.js) épingle aussi un encadré seul (type « notion »).
// - Le bouton « — » réduit la note à sa barre (on la déplie du même bouton).
// - Une page entière s'affiche dans un cadre (iframe) allégé : sans en-tête ni menus
//   (html[data-note], posé par overrides/main.html quand la page est dans un cadre).
//   Un lien cliqué dans la note s'ouvre dans la fenêtre principale.
// - Notes mémorisées dans le navigateur (localStorage « notes-epinglees ») : elles
//   restent d'une visite à l'autre et entre les onglets, jusqu'à la croix. Une page
//   épinglée s'ouvre sur la version (simplifiée / papier) et à l'endroit où on était,
//   puis retient où on en est dans la note (localStorage « notes-defilement »).
(() => {
  const CLE = "notes-epinglees";
  const CLE_DEFIL = "notes-defilement"; // { chemin: { v: "papier"|"simplifiee", y } }

  function lireDefil() {
    try { return JSON.parse(localStorage.getItem(CLE_DEFIL)) || {}; } catch { return {}; }
  }
  function ecrireDefil(chemin, valeur) {
    const tout = lireDefil();
    if (valeur) tout[chemin] = { ...tout[chemin], ...valeur };
    else delete tout[chemin];
    try { localStorage.setItem(CLE_DEFIL, JSON.stringify(tout)); } catch { /* stockage indisponible */ }
  }

  // Input de l'onglet « Version papier » / « Version simplifiée » de la page
  function ongletVersion(nom) {
    for (const label of document.querySelectorAll(".md-content .tabbed-set > .tabbed-labels > label")) {
      if (label.textContent.trim().toLowerCase() === nom) {
        return document.getElementById(label.htmlFor) || null;
      }
    }
    return null;
  }
  const versionActive = () => (ongletVersion("version papier")?.checked ? "papier" : "simplifiee");

  // ---------- Dans le cadre d'une note : version et défilement retrouvés ----------
  if (window.self !== window.top) {
    let restaure = false;
    const chemin = () => location.pathname;
    const restaurer = () => {
      const m = lireDefil()[chemin()];
      if (!m) return;
      if (m.v === "papier") ongletVersion("version papier")?.click();
      // Après le rendu de l'onglet (et des images lazy au-dessus)
      requestAnimationFrame(() => scrollTo(0, m.y || 0));
      setTimeout(() => scrollTo(0, m.y || 0), 400);
    };
    let minuteurDefil = 0;
    const memoriser = () => {
      if (!restaure) return;
      clearTimeout(minuteurDefil);
      minuteurDefil = setTimeout(() => ecrireDefil(chemin(), { v: versionActive(), y: Math.round(scrollY) }), 200);
    };
    addEventListener("scroll", memoriser, { passive: true });

    // Un lien cliqué dans la note s'ouvre dans la fenêtre principale  ; la note garde sa page
    document.addEventListener("click", (e) => {
      const a = e.target.closest?.("a[href]");
      if (!a || e.defaultPrevented || e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin) { a.target = "_blank"; a.rel = "noopener"; return; }
      if (url.pathname === location.pathname && url.hash) return; // ancre dans la page
      // La navigation instantanée de la note ne doit pas voir ce clic
      e.preventDefault();
      e.stopPropagation();
      if (/\.(jpe?g|png|gif|svg|webp|pdf)$/i.test(url.pathname)) { window.open(url.href, "_blank", "noopener"); return; }
      // Lien temporaire cliqué dans la fenêtre principale : Material l'intercepte
      // (navigation instantanée, adresse et historique à jour)
      const doc = window.top.document;
      const lien = doc.createElement("a");
      lien.href = url.href;
      lien.hidden = true;
      doc.body.append(lien);
      lien.click();
      lien.remove();
    }, true);
    document.addEventListener("change", (e) => { if (e.target.matches?.(".tabbed-set > input")) memoriser(); });
    const initialiserCadre = () => {
      restaure = false;
      restaurer();
      setTimeout(() => { restaure = true; }, 600);
    };
    if (typeof document$ !== "undefined") document$.subscribe(initialiserCadre);
    else document.addEventListener("DOMContentLoaded", initialiserCadre);
    return;
  }

  const MARGE = 16;
  const MIN_L = 180, MIN_H = 120;

  // ---------- Mémoire ----------
  let notes = [];
  // Les objets déjà affichés sont réutilisés : les fenêtres gardent la même note
  function lire() {
    let liste = notes;
    try { liste = JSON.parse(localStorage.getItem(CLE)) || []; } catch { /* stockage indisponible */ }
    if (!Array.isArray(liste)) liste = [];
    notes = liste.map((n) => Object.assign(notes.find((a) => a.id === n.id) || {}, n));
  }
  function ecrire() {
    try { localStorage.setItem(CLE, JSON.stringify(notes)); } catch { /* navigation privée */ }
  }

  const pageCourante = () => location.pathname + location.search;
  const idPage = (chemin) => `page:${chemin}`;
  const idImage = (src) => `image:${new URL(src, location.href).pathname}`;
  const trouver = (id) => notes.find((n) => n.id === id);

  // ---------- Fenêtres ----------
  let zone = null;
  const fenetres = new Map(); // id → élément

  function zoneNotes() {
    if (zone && zone.isConnected) return zone;
    zone = document.createElement("div");
    zone.className = "notes-zone";
    document.body.append(zone);
    return zone;
  }

  // Taille et position par défaut : en bas à droite, à la première place libre
  // (à gauche des notes déjà là, puis au-dessus), sans recouvrir les autres.
  // Sur téléphone, la note prend au plus 60 % de la largeur et 35 % de la hauteur.
  const L_DEFAUT = 320, H_DEFAUT = 240, ECART = 12;
  const seChevauchent = (a, b) =>
    a.x < b.x + b.l && b.x < a.x + a.l && a.y < b.y + b.h && b.y < a.y + a.h;
  function placerParDefaut(note, autres) {
    const l = Math.max(MIN_L, Math.min(L_DEFAUT, innerWidth * 0.6, innerWidth - 2 * MARGE));
    const h = Math.max(MIN_H, Math.min(H_DEFAUT, innerHeight * 0.35, innerHeight - 2 * MARGE));
    const parLigne = Math.max(1, Math.floor((innerWidth - 2 * MARGE + ECART) / (l + ECART)));
    const lignes = Math.max(1, Math.floor((innerHeight - 2 * MARGE + ECART) / (h + ECART)));
    for (let rang = 0; rang < parLigne * lignes; rang++) {
      const col = rang % parLigne, ligne = Math.floor(rang / parLigne);
      const place = {
        x: innerWidth - MARGE - l - col * (l + ECART),
        y: innerHeight - MARGE - h - ligne * (h + ECART), l, h,
      };
      if (!autres.some((n) => !n.plein && seChevauchent(place, n))) return Object.assign(note, place);
    }
    // Écran plein de notes : en bas à droite, par-dessus
    return Object.assign(note, { x: innerWidth - MARGE - l, y: innerHeight - MARGE - h, l, h });
  }

  // Garde la note visible si la fenêtre du navigateur a rétréci
  function borner(note) {
    if (note.y == null) return;
    note.l = Math.max(MIN_L, Math.min(note.l, innerWidth - 2 * MARGE));
    note.h = Math.max(MIN_H, Math.min(note.h, innerHeight - 2 * MARGE));
    note.x = Math.max(MARGE, Math.min(note.x, innerWidth - note.l - MARGE));
    note.y = Math.max(MARGE, Math.min(note.y, innerHeight - note.h - MARGE));
  }

  function appliquer(el, note) {
    borner(note);
    Object.assign(el.style, { left: `${note.x}px`, top: `${note.y}px`, width: `${note.l}px`, height: `${note.h}px` });
    // Réduite : seule la barre reste, collée au bas de la note
    if (note.reduit && !note.plein) {
      Object.assign(el.style, { top: "auto", bottom: `${innerHeight - note.y - note.h}px`, height: "auto" });
    } else {
      el.style.bottom = "";
    }
    el.classList.toggle("est-plein", !!note.plein);
    el.classList.toggle("est-reduite", !!note.reduit && !note.plein);
    const reduire = el.querySelector(".note__reduire");
    reduire.title = note.reduit ? "Déplier la note" : "Réduire la note";
    reduire.setAttribute("aria-label", reduire.title);
    reduire.setAttribute("aria-expanded", String(!note.reduit));
    const plein = el.querySelector(".note__plein");
    plein.title = note.plein ? "Réduire (Échap)" : "Plein écran";
    plein.setAttribute("aria-label", plein.title);
    plein.setAttribute("aria-pressed", String(!!note.plein));
  }

  function auPremierPlan(el) {
    let max = 0;
    for (const f of fenetres.values()) max = Math.max(max, +f.style.zIndex || 0);
    el.style.zIndex = String(max + 1);
  }

  const ICONES = {
    reduire: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 13H5v-2h14z"/></svg>',
    plein: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5h5V3H3v7h2zm5 14H5v-5H3v7h7zm11-5h-2v5h-5v2h7zm-2-4h2V3h-7v2h5z"/></svg>',
    fermer: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 6.41 17.59 5 12 10.59 6.41 5 5 6.41 10.59 12 5 17.59 6.41 19 12 13.41 17.59 19 19 17.59 13.41 12z"/></svg>',
  };

  function creerFenetre(note) {
    const el = document.createElement("section");
    el.className = `note note--${note.type}`;
    el.setAttribute("aria-label", `Note épinglée : ${note.titre}`);

    const barre = document.createElement("header");
    barre.className = "note__barre";
    const titre = document.createElement("a");
    titre.className = "note__titre";
    titre.href = note.url;
    if (note.titreBarreHtml) {
      // Notion épinglée depuis Ctrl+K : titre avec ses formules
      titre.innerHTML = note.titreBarreHtml;
      requestAnimationFrame(() => window.rendreFormules?.(titre));
    } else {
      titre.textContent = note.titre;
    }
    titre.title = `Ouvrir « ${note.titre} »`;
    const plein = document.createElement("button");
    plein.type = "button";
    plein.className = "note__bouton note__plein";
    plein.innerHTML = ICONES.plein;
    const fermer = document.createElement("button");
    fermer.type = "button";
    fermer.className = "note__bouton note__fermer";
    fermer.title = "Retirer la note";
    fermer.setAttribute("aria-label", fermer.title);
    fermer.innerHTML = ICONES.fermer;
    const reduire = document.createElement("button");
    reduire.type = "button";
    reduire.className = "note__bouton note__reduire";
    reduire.innerHTML = ICONES.reduire;
    barre.append(titre, reduire, plein, fermer);

    const corps = document.createElement("div");
    corps.className = "note__corps";
    if (note.type === "image") {
      const img = document.createElement("img");
      img.src = note.src;
      img.alt = note.titre;
      img.draggable = false;
      corps.append(img);
    } else if (note.type === "notion") {
      // Encadré venu de la recherche Ctrl+K (notions.js)
      const bloc = document.createElement("div");
      bloc.className = "md-typeset note__notion";
      bloc.innerHTML = note.genre === "section"
        ? `<h3 class="note__section-titre"></h3>${note.html}`
        : `<div class="admonition ${note.genre}"><p class="admonition-title"></p>${note.html}</div>`;
      bloc.querySelector(".admonition-title, .note__section-titre").innerHTML = note.titreHtml || note.titre;
      corps.append(bloc);
      requestAnimationFrame(() => window.rendreFormules?.(bloc));
    } else {
      const cadre = document.createElement("iframe");
      cadre.src = note.url;
      cadre.title = note.titre;
      cadre.loading = "lazy";
      corps.append(cadre);
    }

    const poignee = document.createElement("div");
    poignee.className = "note__poignee";
    poignee.title = "Redimensionner";

    el.append(barre, corps, poignee);

    reduire.addEventListener("click", () => basculerReduit(note.id));
    plein.addEventListener("click", () => basculerPlein(note.id));
    fermer.addEventListener("click", () => retirer(note.id));
    barre.addEventListener("dblclick", (e) => { if (!e.target.closest("a, button")) basculerPlein(note.id); });
    el.addEventListener("pointerdown", () => auPremierPlan(el), true);
    glisser(barre, el, note, "deplacer");
    glisser(poignee, el, note, "redimensionner");
    return el;
  }

  // Déplacement (barre) et redimensionnement (coin en haut à gauche)
  function glisser(prise, el, note, mode) {
    prise.addEventListener("pointerdown", (e) => {
      if (e.button !== 0 || note.plein || e.target.closest("a, button")) return;
      if (mode === "redimensionner" && note.reduit) return;
      e.preventDefault();
      prise.setPointerCapture(e.pointerId);
      el.classList.add("est-manipulee"); // l'iframe ne capte plus la souris pendant le geste
      const depart = { px: e.clientX, py: e.clientY, x: note.x, y: note.y, l: note.l, h: note.h };
      const bouger = (ev) => {
        const dx = ev.clientX - depart.px, dy = ev.clientY - depart.py;
        if (mode === "deplacer") {
          note.x = depart.x + dx;
          note.y = depart.y + dy;
        } else {
          // Le bord droit et le bas restent en place
          const l = Math.max(MIN_L, Math.min(depart.l - dx, depart.x + depart.l - MARGE));
          const h = Math.max(MIN_H, Math.min(depart.h - dy, depart.y + depart.h - MARGE));
          note.x = depart.x + depart.l - l;
          note.y = depart.y + depart.h - h;
          note.l = l;
          note.h = h;
        }
        appliquer(el, note);
      };
      const finir = () => {
        prise.removeEventListener("pointermove", bouger);
        prise.removeEventListener("pointerup", finir);
        prise.removeEventListener("pointercancel", finir);
        el.classList.remove("est-manipulee");
        ecrire();
      };
      prise.addEventListener("pointermove", bouger);
      prise.addEventListener("pointerup", finir);
      prise.addEventListener("pointercancel", finir);
    });
  }

  // Affiche les notes mémorisées (sans recharger celles déjà ouvertes)
  function afficher() {
    const z = zoneNotes();
    for (const [id, el] of fenetres) {
      if (!trouver(id)) { el.remove(); fenetres.delete(id); }
    }
    notes.forEach((note) => {
      if (note.x == null) placerParDefaut(note, notes.filter((n) => n !== note && n.x != null));
      let el = fenetres.get(note.id);
      if (!el) {
        el = creerFenetre(note);
        fenetres.set(note.id, el);
        z.append(el);
        auPremierPlan(el);
      }
      appliquer(el, note);
    });
    majBoutons();
  }

  // ---------- Actions ----------
  function epingler(note) {
    if (trouver(note.id)) return;
    lire();
    notes.push(note);
    ecrire();
    afficher();
  }

  function retirer(id) {
    lire();
    const note = trouver(id);
    if (note?.type === "page") ecrireDefil(new URL(note.url, location.href).pathname, null);
    notes = notes.filter((n) => n.id !== id);
    ecrire();
    afficher();
  }

  function basculerReduit(id) {
    const note = trouver(id);
    if (!note) return;
    note.reduit = !note.reduit;
    if (note.reduit) note.plein = false;
    ecrire();
    appliquer(fenetres.get(id), note);
  }

  function basculerPlein(id) {
    const note = trouver(id);
    if (!note) return;
    note.plein = !note.plein;
    if (note.plein) note.reduit = false;
    ecrire();
    const el = fenetres.get(id);
    appliquer(el, note);
    if (note.plein) auPremierPlan(el);
  }

  function titrePage() {
    const h1 = document.querySelector(".md-content h1");
    return (h1?.textContent || document.title.split(" - ")[0]).replace(/¶/g, "").trim();
  }

  // ---------- Boutons « épingler » ----------
  function etatBouton(b, epingle, libelle) {
    b.classList.toggle("est-epingle", epingle);
    b.setAttribute("aria-pressed", String(epingle));
    b.title = epingle ? "Retirer la note" : libelle;
    b.setAttribute("aria-label", b.title);
  }

  function majBoutons() {
    document.querySelectorAll(".note-epingler").forEach((b) => {
      etatBouton(b, !!trouver(idPage(pageCourante())), "Épingler cette page en note");
    });
    document.querySelectorAll(".note-epingler-image").forEach((b) => {
      etatBouton(b, !!trouver(b.dataset.id), "Épingler cette page en note");
    });
  }

  function placerBoutonsImages() {
    document.querySelectorAll(".md-content img.papier").forEach((img) => {
      const support = img.closest("p") || img.parentElement;
      if (!support || support.querySelector(".note-epingler-image")) return;
      support.classList.add("note-support");
      const b = document.createElement("button");
      b.type = "button";
      b.className = "note-epingler-image";
      b.dataset.id = idImage(img.currentSrc || img.src);
      b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 12V4h1V2H7v2h1v8l-2 2v2h5.2v6h1.6v-6H18v-2z"/></svg>';
      support.append(b);
    });
  }

  document.addEventListener("click", (e) => {
    const page = e.target.closest?.(".note-epingler");
    if (page) {
      const id = idPage(pageCourante());
      if (trouver(id)) { retirer(id); return; }
      // La note s'ouvrira sur la même version (simplifiée / papier), au même endroit
      ecrireDefil(location.pathname, { v: versionActive(), y: Math.round(scrollY) });
      epingler({ id, type: "page", url: pageCourante(), titre: titrePage() });
      return;
    }
    const image = e.target.closest?.(".note-epingler-image");
    if (image) {
      e.preventDefault();
      const img = image.parentElement.querySelector("img.papier");
      if (!img) return;
      const id = image.dataset.id;
      if (trouver(id)) { retirer(id); return; }
      // Légende « titre de la diapo · Support, page 8 » → « Support, page 8 — titre »
      let legende = image.parentElement.nextElementSibling?.classList.contains("papier-legende")
        ? image.parentElement.nextElementSibling.textContent.trim() : "";
      const morceaux = legende.split(" · ");
      if (morceaux.length > 1) legende = `${morceaux.pop()} — ${morceaux.join(" · ")}`;
      epingler({
        id, type: "image", src: img.currentSrc || img.src,
        url: pageCourante(), titre: legende || img.alt || titrePage(),
      });
    }
  });

  // Échap : sort du plein écran de la note du dessus
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    const pleines = [...fenetres.entries()].filter(([id]) => trouver(id)?.plein);
    if (!pleines.length) return;
    pleines.sort((a, b) => (+b[1].style.zIndex || 0) - (+a[1].style.zIndex || 0));
    basculerPlein(pleines[0][0]);
  });

  let minuteur = 0;
  window.addEventListener("resize", () => {
    clearTimeout(minuteur);
    minuteur = setTimeout(() => { for (const n of notes) { const el = fenetres.get(n.id); if (el) appliquer(el, n); } }, 100);
  });

  // Notes ajoutées ou retirées dans un autre onglet
  window.addEventListener("storage", (e) => {
    if (e.key !== CLE) return;
    lire();
    afficher();
  });

  function initialiser() {
    lire();
    placerBoutonsImages();
    afficher();
  }

  // Pour les autres scripts (recherche Ctrl+K) : épingler une note, savoir si elle l'est
  window.notes = {
    epingler: (note) => epingler(note),
    retirer: (id) => retirer(id),
    estEpinglee: (id) => !!trouver(id),
  };

  if (typeof document$ !== "undefined") document$.subscribe(initialiser);
  else document.addEventListener("DOMContentLoaded", initialiser);
})();
