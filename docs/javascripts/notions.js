// Recherche instantanée des notions (Ctrl+K / ⌘K, ou bouton « Notions » de l'en-tête).
//
// - Cherche dans tous les encadrés « definition », « theoreme », « methode » et
//   « piege » du site, et dans les sections (titres h2 / h3 des matières et leur
//   texte) : data/notions.json, généré par hooks/notions.py, téléchargé une fois.
// - L'aperçu d'une section est lu dans sa page (téléchargée à la demande, gardée en
//   mémoire) : l'index ne contient que ses mots.
// - L'encadré choisi s'affiche sur place, formules comprises : pas besoin de quitter
//   la page. Entrée l'épingle en post-it (notes.js), Ctrl+Entrée ouvre sa page.
// - Classement : titre > section > page / matière > contenu ; la matière de la page
//   en cours et le semestre affiché passent devant. Filtres par type et « Cette matière ».
// - Sans recherche : les notions consultées récemment (localStorage « notions-recentes »),
//   puis celles de la page en cours, puis le reste de la matière.
(() => {
  if (window.self !== window.top) return; // pas dans le cadre d'une note épinglée

  const TYPES = {
    definition: { libelle: "Définition", pluriel: "Définitions" },
    theoreme: { libelle: "Théorème", pluriel: "Théorèmes" },
    methode: { libelle: "Méthode", pluriel: "Méthodes" },
    piege: { libelle: "Piège", pluriel: "Pièges" },
    section: { libelle: "Section", pluriel: "Sections" },
  };
  const CLE_RECENTES = "notions-recentes";
  const MAX_RESULTATS = 60;
  const mac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);

  // ---------- Données ----------
  function racineSite() {
    try {
      const config = JSON.parse(document.getElementById("__config").textContent);
      return new URL(config.base + "/", location.href);
    } catch {
      return new URL("/", location.href);
    }
  }
  const base = () => racineSite().pathname;

  const normaliser = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/\\[a-z]+|[\\{}()[\]^_$]/g, " ").replace(/[^a-z0-9+\-=<>'’]+/g, " ").trim();
  const texteDe = (html) => {
    const d = document.createElement("div");
    d.innerHTML = html;
    return d.textContent || "";
  };
  // Racine de la matière d'une adresse : /P2-PLUS/<categorie>/<matiere>/
  function racineMatiere(chemin) {
    const b = base();
    if (!chemin.startsWith(b)) return "";
    const morceaux = chemin.slice(b.length).split("/").filter(Boolean);
    return morceaux.length >= 2 ? `${b}${morceaux[0]}/${morceaux[1]}/` : "";
  }

  let notions = null;
  let chargement = null;
  function charger() {
    chargement ??= fetch(new URL("data/notions.json", racineSite()))
      .then((r) => (r.ok ? r.json() : []))
      .then((liste) => {
        notions = liste.map((n) => {
          const titre = (texteDe(n.ti) || TYPES[n.t]?.libelle || "")
            .replace(/\\[()[\]]/g, "").replace(/\\(d?frac|left|right|mathrm|text)\b/g, "").replace(/\s+/g, " ").trim();
          const code = (n.m.match(/\(([A-Z]{2}(\d)\d{2}[A-Z]?)\)\s*$/) || []);
          return {
            ...n,
            titre,
            code: code[1] || "",
            semestre: code[2] || "",
            nomMatiere: n.m.replace(/\s*\([^)]*\)\s*$/, ""),
            racine: racineMatiere(new URL(n.u, location.href).pathname),
            nt: normaliser(titre),
            ns: normaliser(n.s),
            np: normaliser(`${n.p} ${n.m} ${TYPES[n.t]?.libelle || ""}`),
            nc: n.t === "section" ? n.x : normaliser(texteDe(n.c)),
          };
        });
        return notions;
      })
      .catch(() => { chargement = null; return []; });
    return chargement;
  }

  // ---------- Recherche ----------
  function score(n, mots) {
    let total = 0;
    for (const mot of mots) {
      const debutMot = new RegExp(`(^| )${mot.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}`);
      if (n.nt.includes(mot)) total += debutMot.test(n.nt) ? 14 : 9;
      else if (n.ns.includes(mot)) total += debutMot.test(n.ns) ? 6 : 4;
      else if (n.np.includes(mot)) total += 3;
      else if (n.nc.includes(mot)) total += (debutMot.test(n.nc) ? 1.5 : 1) * (n.t === "section" ? 0.7 : 1);
      else return 0; // tous les mots doivent être trouvés
    }
    if (n.nt === mots.join(" ")) total += 10;
    return total;
  }

  const etat = { filtre: "", matiere: false, resultats: [], choisi: 0 };

  function semestreAffiche() { return document.documentElement.dataset.semestre || ""; }
  function matiereCourante() { return racineMatiere(location.pathname); }

  function rechercher(requete) {
    if (!notions) return [];
    const ici = matiereCourante();
    const semestre = semestreAffiche();
    const garder = (n) => (!etat.filtre || n.t === etat.filtre) && (!etat.matiere || n.racine === ici);
    const mots = normaliser(requete).split(" ").filter(Boolean);

    if (!mots.length) {
      // Récentes, puis la page en cours, puis le reste de la matière (les sections,
      // déjà dans la table des matières, seulement avec le filtre « Sections »)
      const page = location.pathname;
      const proposer = (n) => garder(n) && (n.t !== "section" || etat.filtre === "section");
      const recentes = lireRecentes().map((u) => notions.find((n) => n.u === u)).filter(Boolean).filter(garder);
      const surLaPage = notions.filter((n) => n.u.split("#")[0] === page && proposer(n) && !recentes.includes(n));
      const deLaMatiere = ici ? notions.filter((n) => n.racine === ici && proposer(n)
        && !recentes.includes(n) && !surLaPage.includes(n)) : [];
      const liste = [...recentes.map((n) => ({ n, groupe: "Consultées récemment" })),
        ...surLaPage.map((n) => ({ n, groupe: "Sur cette page" })),
        ...deLaMatiere.map((n) => ({ n, groupe: "Dans cette matière" }))];
      if (!liste.length && (etat.filtre || etat.matiere)) {
        return notions.filter(garder).slice(0, MAX_RESULTATS).map((n) => ({ n, groupe: "" }));
      }
      return liste.slice(0, MAX_RESULTATS);
    }

    const trouves = [];
    for (const n of notions) {
      if (!garder(n)) continue;
      let s = score(n, mots);
      if (!s) continue;
      if (ici && n.racine === ici) s += 4;
      if (semestre && n.semestre === semestre) s += 2;
      if (n.t === "definition" || n.t === "theoreme") s += 1; // à égalité : le cours d'abord
      trouves.push({ n, s });
    }
    trouves.sort((a, b) => b.s - a.s);
    return trouves.slice(0, MAX_RESULTATS).map(({ n }) => ({ n, groupe: "" }));
  }

  // ---------- Aperçu d'une section : lu dans sa page ----------
  const pages = new Map(); // chemin → Promise<Document | null>
  function documentDe(chemin) {
    if (!pages.has(chemin)) {
      pages.set(chemin, fetch(chemin)
        .then((r) => (r.ok ? r.text() : Promise.reject()))
        .then((t) => new DOMParser().parseFromString(t, "text/html"))
        .catch(() => { pages.delete(chemin); return null; }));
      if (pages.size > 15) pages.delete(pages.keys().next().value);
    }
    return pages.get(chemin);
  }

  const TAILLE_APERCU = 7000;
  const sections = new Map(); // u → Promise<{ html, suite } | null>
  function extraireSection(n) {
    if (!sections.has(n.u)) {
      sections.set(n.u, (async () => {
        const [chemin, ancre] = n.u.split("#");
        const doc = await documentDe(chemin);
        const titre = doc?.getElementById(decodeURIComponent(ancre || ""));
        if (!titre) return null;
        const bloc = document.createElement("div");
        let taille = 0, suite = false;
        for (let el = titre.nextElementSibling; el; el = el.nextElementSibling) {
          if (/^H[1-3]$/.test(el.tagName)) break;
          if (taille > TAILLE_APERCU) { suite = true; break; }
          taille += el.outerHTML.length;
          bloc.append(document.importNode(el, true));
        }
        // Adresses relatives à la page d'origine ; ids renommés (onglets…) pour ne
        // pas se mélanger avec ceux de la page affichée
        const origine = new URL(chemin, location.href);
        bloc.querySelectorAll("[src], [href]").forEach((el) => {
          for (const attr of ["src", "href"]) {
            const v = el.getAttribute(attr);
            if (v != null) el.setAttribute(attr, new URL(v, origine).href);
          }
        });
        bloc.querySelectorAll(".headerlink").forEach((a) => a.remove());
        bloc.querySelectorAll("[id]").forEach((el) => { el.id = `apercu-${el.id}`; });
        bloc.querySelectorAll("label[for]").forEach((el) => { el.htmlFor = `apercu-${el.htmlFor}`; });
        bloc.querySelectorAll("img[loading]").forEach((img) => img.removeAttribute("loading"));
        return { html: bloc.innerHTML, suite };
      })().catch(() => null));
    }
    return sections.get(n.u).then((r) => { if (!r) sections.delete(n.u); return r; });
  }

  // ---------- Récentes ----------
  function lireRecentes() {
    try { return JSON.parse(localStorage.getItem(CLE_RECENTES)) || []; } catch { return []; }
  }
  function ajouterRecente(u) {
    const liste = [u, ...lireRecentes().filter((x) => x !== u)].slice(0, 8);
    try { localStorage.setItem(CLE_RECENTES, JSON.stringify(liste)); } catch { /* stockage indisponible */ }
  }

  // ---------- Fenêtre ----------
  let dialogue = null, champ = null, liste = null, apercu = null, filtres = null, puceMatiere = null;
  let minuteurRecente = 0, minuteurFormules = 0;

  const ICONE_LOUPE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 3A6.5 6.5 0 0 1 16 9.5c0 1.61-.59 3.09-1.56 4.23l.27.27h.79l5 5-1.5 1.5-5-5v-.79l-.27-.27A6.52 6.52 0 0 1 9.5 16 6.5 6.5 0 0 1 3 9.5 6.5 6.5 0 0 1 9.5 3m0 2C7 5 5 7 5 9.5S7 14 9.5 14 14 12 14 9.5 12 5 9.5 5"/></svg>';
  const ICONE_PUNAISE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 12V4h1V2H7v2h1v8l-2 2v2h5.2v6h1.6v-6H18v-2z"/></svg>';
  const ICONE_OUVRIR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3m-2 16H5V5h7V3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7h-2z"/></svg>';
  const raccourci = mac ? "⌘K" : "Ctrl K";

  function creerDialogue() {
    dialogue = document.createElement("dialog");
    dialogue.className = "notions";
    dialogue.setAttribute("aria-label", "Rechercher une notion");
    dialogue.innerHTML = `
      <div class="notions__tete">
        ${ICONE_LOUPE}
        <input type="search" class="notions__champ" placeholder="Définition, théorème, méthode, piège…"
               autocomplete="off" spellcheck="false" role="combobox" aria-expanded="true"
               aria-controls="notions-liste" aria-autocomplete="list">
        <kbd class="notions__echap">Échap</kbd>
      </div>
      <div class="notions__filtres" role="group" aria-label="Filtrer"></div>
      <div class="notions__corps">
        <ul class="notions__liste" id="notions-liste" role="listbox" aria-label="Notions"></ul>
        <div class="notions__apercu" aria-live="polite"></div>
      </div>
      <div class="notions__pied">
        <span><kbd>↑</kbd><kbd>↓</kbd> choisir</span>
        <span><kbd>Entrée</kbd> épingler en post-it</span>
        <span><kbd>${mac ? "⌘" : "Ctrl"}</kbd><kbd>Entrée</kbd> ouvrir la page</span>
      </div>`;
    champ = dialogue.querySelector(".notions__champ");
    liste = dialogue.querySelector(".notions__liste");
    apercu = dialogue.querySelector(".notions__apercu");
    filtres = dialogue.querySelector(".notions__filtres");

    const puce = (libelle, valeur) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "notions__filtre";
      if (valeur) b.dataset.type = valeur;
      b.textContent = libelle;
      b.addEventListener("click", () => { etat.filtre = valeur; majFiltres(); actualiser(); champ.focus(); });
      return b;
    };
    filtres.append(puce("Tout", ""));
    for (const [t, { pluriel }] of Object.entries(TYPES)) filtres.append(puce(pluriel, t));
    puceMatiere = document.createElement("button");
    puceMatiere.type = "button";
    puceMatiere.className = "notions__filtre notions__filtre--matiere";
    puceMatiere.textContent = "Cette matière";
    puceMatiere.addEventListener("click", () => { etat.matiere = !etat.matiere; majFiltres(); actualiser(); champ.focus(); });
    filtres.append(puceMatiere);

    champ.addEventListener("input", () => { etat.choisi = 0; actualiser(); });
    champ.addEventListener("keydown", clavier);
    // Clic sur le fond : fermer
    dialogue.addEventListener("click", (e) => { if (e.target === dialogue) fermer(); });
    dialogue.addEventListener("close", () => { clearTimeout(minuteurRecente); });
    document.body.append(dialogue);
  }

  function majFiltres() {
    filtres.querySelectorAll(".notions__filtre:not(.notions__filtre--matiere)").forEach((b) => {
      b.setAttribute("aria-pressed", String((b.dataset.type || "") === etat.filtre));
    });
    const ici = matiereCourante();
    puceMatiere.hidden = !ici;
    if (!ici) etat.matiere = false;
    puceMatiere.setAttribute("aria-pressed", String(etat.matiere));
  }

  function actualiser() {
    etat.resultats = rechercher(champ.value);
    etat.choisi = Math.min(etat.choisi, Math.max(0, etat.resultats.length - 1));
    liste.replaceChildren();
    let groupe = null;
    etat.resultats.forEach(({ n, groupe: g }, i) => {
      if (g && g !== groupe) {
        groupe = g;
        const titre = document.createElement("li");
        titre.className = "notions__groupe";
        titre.setAttribute("role", "presentation");
        titre.textContent = g;
        liste.append(titre);
      }
      const li = document.createElement("li");
      li.className = "notions__resultat";
      li.id = `notion-resultat-${i}`;
      li.setAttribute("role", "option");
      li.dataset.i = i;
      li.innerHTML = `
        <span class="notions__type" data-type="${n.t}">${TYPES[n.t]?.libelle || ""}</span>
        <span class="notions__texte">
          <span class="notions__titre"></span>
          <span class="notions__lieu"></span>
        </span>`;
      li.querySelector(".notions__titre").innerHTML = n.ti || n.titre;
      li.querySelector(".notions__lieu").textContent =
        [n.code || n.nomMatiere, n.p, n.s].filter(Boolean).join(" · ");
      li.addEventListener("mousemove", () => { if (etat.choisi !== i) choisir(i, false); });
      li.addEventListener("click", () => { choisir(i, false); epinglerChoisi(); });
      liste.append(li);
    });
    if (!etat.resultats.length) {
      const vide = document.createElement("li");
      vide.className = "notions__vide";
      vide.textContent = notions
        ? (champ.value.trim() ? "Aucune notion trouvée." : "Tape le nom d'une notion : Taylor, Kleene, entropie, 3FN…")
        : "Chargement des notions…";
      liste.append(vide);
    }
    choisir(etat.choisi, true);
    clearTimeout(minuteurFormules);
    minuteurFormules = setTimeout(() => window.rendreFormules?.(liste), 120);
  }

  function choisir(i, defiler) {
    etat.choisi = i;
    liste.querySelectorAll(".notions__resultat").forEach((li) => {
      const actif = +li.dataset.i === i;
      li.classList.toggle("est-choisi", actif);
      li.setAttribute("aria-selected", String(actif));
      if (actif && defiler) li.scrollIntoView({ block: "nearest" });
    });
    champ.setAttribute("aria-activedescendant", etat.resultats.length ? `notion-resultat-${i}` : "");
    montrerApercu(etat.resultats[i]?.n);
  }

  const idNote = (n) => `notion:${n.u}`;

  function montrerApercu(n) {
    clearTimeout(minuteurRecente);
    if (!n) { apercu.replaceChildren(); apercu.classList.add("est-vide"); return; }
    apercu.classList.remove("est-vide");
    const epinglee = window.notes?.estEpinglee(idNote(n));
    const contenu = n.t === "section"
      ? `<div class="md-typeset notions__section"><h3 class="notions__section-titre"></h3>
           <div class="notions__section-corps"><p class="notions__attente">Chargement de la section…</p></div></div>`
      : `<div class="md-typeset notions__encadre">
           <div class="admonition ${n.t}"><p class="admonition-title"></p>${n.c}</div></div>`;
    apercu.innerHTML = `
      <p class="notions__chemin"></p>
      ${contenu}
      <div class="notions__actions">
        <button type="button" class="notions__action notions__action--epingler${epinglee ? " est-epingle" : ""}">
          ${ICONE_PUNAISE}<span>${epinglee ? "Retirer le post-it" : "Épingler en post-it"}</span></button>
        <a class="notions__action notions__action--ouvrir" href="${n.u}">${ICONE_OUVRIR}<span>Ouvrir la page</span></a>
      </div>`;
    apercu.querySelector(".notions__chemin").textContent = [n.m, n.p, n.s].filter(Boolean).join(" › ");
    apercu.querySelector(".admonition-title, .notions__section-titre").innerHTML = n.ti || TYPES[n.t]?.libelle || "";
    if (n.t === "section") {
      extraireSection(n).then((r) => {
        if (etat.resultats[etat.choisi]?.n !== n || !dialogue.open) return; // autre choix entre-temps
        const corps = apercu.querySelector(".notions__section-corps");
        if (!r) { corps.innerHTML = '<p class="notions__attente">Aperçu indisponible : ouvre la page.</p>'; return; }
        corps.innerHTML = r.html + (r.suite ? '<p class="notions__suite">… la suite est sur la page.</p>' : "");
        window.rendreFormules?.(corps);
      });
    }
    apercu.querySelector(".notions__action--epingler").addEventListener("click", epinglerChoisi);
    apercu.querySelector(".notions__action--ouvrir").addEventListener("click", (e) => {
      if (e.ctrlKey || e.metaKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      ouvrirChoisi();
    });
    window.rendreFormules?.(apercu);
    // Restée affichée un moment : comptée comme consultée
    minuteurRecente = setTimeout(() => ajouterRecente(n.u), 1500);
  }

  async function epinglerChoisi() {
    const n = etat.resultats[etat.choisi]?.n;
    if (!n || !window.notes) return;
    ajouterRecente(n.u);
    const id = idNote(n);
    if (window.notes.estEpinglee(id)) { window.notes.retirer(id); montrerApercu(n); return; }
    let html = n.c;
    if (n.t === "section") {
      const r = await extraireSection(n);
      if (!r) { ouvrirChoisi(); return; } // page injoignable : on y va
      html = r.html + (r.suite ? `<p class="notions__suite"><a href="${n.u}">… la suite est sur la page.</a></p>` : "");
    }
    window.notes.epingler({
      id, type: "notion", genre: n.t, url: n.u,
      titre: n.t === "section" ? n.titre : `${TYPES[n.t]?.libelle || ""} · ${n.titre}`,
      titreHtml: n.ti || n.titre, html,
      titreBarreHtml: n.t === "section" ? (n.ti || n.titre) : `${TYPES[n.t]?.libelle || ""} · ${n.ti || n.titre}`,
    });
    fermer();
  }

  function ouvrirChoisi() {
    const n = etat.resultats[etat.choisi]?.n;
    if (!n) return;
    ajouterRecente(n.u);
    fermer();
    // Lien cliqué : navigation instantanée de Material
    const a = document.createElement("a");
    a.href = n.u;
    a.hidden = true;
    document.body.append(a);
    a.click();
    a.remove();
  }

  function clavier(e) {
    const nb = etat.resultats.length;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (nb) choisir((etat.choisi + (e.key === "ArrowDown" ? 1 : nb - 1)) % nb, true);
    } else if (e.key === "Enter") {
      e.preventDefault();
      if (e.ctrlKey || e.metaKey) ouvrirChoisi();
      else epinglerChoisi();
    }
  }

  async function ouvrir() {
    if (!dialogue) creerDialogue();
    if (dialogue.open) { champ.select(); return; }
    majFiltres();
    dialogue.showModal();
    champ.select();
    actualiser();
    if (!notions) { await charger(); if (dialogue.open) actualiser(); }
  }
  function fermer() { if (dialogue?.open) dialogue.close(); }

  // ---------- Raccourci et bouton ----------
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && !e.altKey && !e.shiftKey && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (dialogue?.open) fermer();
      else ouvrir();
    }
  });

  function placerBouton() {
    if (document.querySelector(".notions-bouton")) return;
    const voisin = document.querySelector(".semestre-bouton")
      || document.querySelector('.md-header__option[data-md-component="palette"]');
    if (!voisin) return;
    const b = document.createElement("button");
    b.type = "button";
    b.className = "md-header__button notions-bouton";
    b.title = `Rechercher une notion (${raccourci})`;
    b.setAttribute("aria-label", b.title);
    b.innerHTML = `${ICONE_LOUPE}<span class="notions-bouton__texte">Notions</span><kbd>${raccourci}</kbd>`;
    b.addEventListener("click", ouvrir);
    voisin.before(b);
  }

  // Préchargement discret quand le navigateur est libre : la 1re recherche est immédiate
  function prechauffer() {
    const lancer = () => charger();
    if ("requestIdleCallback" in window) requestIdleCallback(lancer, { timeout: 8000 });
    else setTimeout(lancer, 3000);
  }

  function initialiser() {
    placerBouton();
    fermer();
  }

  if (typeof document$ !== "undefined") document$.subscribe(initialiser);
  else document.addEventListener("DOMContentLoaded", initialiser);
  prechauffer();
})();
