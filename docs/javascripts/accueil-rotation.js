// Accueil simplifié : une carte par catégorie (Maths, Physique, Informatique) qui
// fait défiler ses matières.
//
// - docs/index.md garde, pour chaque semestre, un titre ### par catégorie suivi de
//   sa grille de cartes (ajouter_cours.py y ajoute les nouvelles matières). Ce script
//   les remplace par une seule grille de cartes « catégorie ».
// - Chaque carte montre une matière à la fois ; une barre se remplit en DUREE ms puis
//   la matière suivante arrive. Le survol (ou le focus clavier) met en pause, les
//   points en bas permettent de choisir une matière.
// - La barre est une animation CSS : son « animationend » fait avancer la carte. Elle
//   ne tourne donc pas quand le semestre est masqué ni pendant une pause.
// - Avec « réduire les animations », pas de défilement automatique (points seuls).
// - Sans JavaScript, les grilles d'origine restent affichées.
(() => {
  const DUREE = 2000;
  const reduire = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function texte(el) {
    const copie = el.cloneNode(true);
    copie.querySelectorAll(".headerlink").forEach((a) => a.remove());
    return copie;
  }

  function construireCarte(titre, grille) {
    const matieres = [...grille.querySelectorAll(":scope > ul > li")];
    if (!matieres.length) return null;

    const carte = document.createElement("li");
    carte.className = "rotation-carte";
    carte.style.setProperty("--rotation-duree", `${DUREE}ms`);

    // En-tête : icône et nom de la catégorie, lien vers sa page
    const lienMatiere = matieres[0].querySelector("a[href]");
    const entete = document.createElement(lienMatiere ? "a" : "div");
    entete.className = "rotation-categorie";
    if (lienMatiere) entete.href = new URL("../", lienMatiere.href).href;
    const nom = document.createElement("span");
    nom.className = "rotation-categorie__nom";
    nom.append(...texte(titre).childNodes);
    const nombre = document.createElement("span");
    nombre.className = "rotation-categorie__nombre";
    nombre.textContent = `${matieres.length} matière${matieres.length > 1 ? "s" : ""}`;
    entete.append(nom, nombre);
    if (lienMatiere) entete.title = `Toutes les matières : ${nom.textContent.trim()}`;

    // Matières : une « diapo » chacune, empilées (la carte prend la hauteur de la plus haute)
    const scene = document.createElement("div");
    scene.className = "rotation-scene";
    scene.setAttribute("aria-live", "polite");
    const diapos = matieres.map((li, i) => {
      const d = document.createElement("div");
      d.className = "rotation-diapo";
      d.append(...li.childNodes);
      d.setAttribute("role", "group");
      d.setAttribute("aria-roledescription", "matière");
      d.setAttribute("aria-label", `${i + 1} sur ${matieres.length}`);
      scene.append(d);
      return d;
    });

    // Pied : barre de progression et un point par matière
    const pied = document.createElement("div");
    pied.className = "rotation-pied";
    const barre = document.createElement("div");
    barre.className = "rotation-barre";
    const remplissage = document.createElement("span");
    barre.append(remplissage);
    const points = document.createElement("div");
    points.className = "rotation-points";
    const boutons = diapos.map((d, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "rotation-point";
      const nomMatiere = d.querySelector("strong")?.textContent.trim() || `Matière ${i + 1}`;
      b.title = nomMatiere;
      b.setAttribute("aria-label", `Voir ${nomMatiere}`);
      b.addEventListener("click", () => montrer(i));
      points.append(b);
      return b;
    });
    pied.append(barre, points);
    if (diapos.length < 2) pied.classList.add("est-seule");

    carte.append(entete, scene, pied);

    let actuelle = -1;
    function montrer(i) {
      actuelle = (i + diapos.length) % diapos.length;
      diapos.forEach((d, j) => {
        const active = j === actuelle;
        d.classList.toggle("est-active", active);
        d.toggleAttribute("inert", !active);
        d.setAttribute("aria-hidden", String(!active));
      });
      boutons.forEach((b, j) => b.setAttribute("aria-current", String(j === actuelle)));
      // Relance la barre depuis le début
      remplissage.classList.remove("est-en-cours");
      void remplissage.offsetWidth;
      if (diapos.length > 1 && !reduire) remplissage.classList.add("est-en-cours");
    }
    remplissage.addEventListener("animationend", () => montrer(actuelle + 1));
    montrer(0);
    return carte;
  }

  function transformer() {
    document.querySelectorAll(".semestre-bloc").forEach((bloc) => {
      if (!bloc.querySelector(":scope > h2.semestre") || bloc.querySelector(".accueil-rotation")) return;
      const paires = [];
      for (const titre of bloc.querySelectorAll(":scope > h3")) {
        const grille = titre.nextElementSibling;
        if (grille?.matches(".grid.cards")) paires.push([titre, grille]);
      }
      if (!paires.length) return;

      const conteneur = document.createElement("div");
      conteneur.className = "grid cards accueil-rotation";
      const liste = document.createElement("ul");
      conteneur.append(liste);
      for (const [titre, grille] of paires) {
        const carte = construireCarte(titre, grille);
        if (carte) liste.append(carte);
      }
      paires[0][0].before(conteneur);
      for (const [titre, grille] of paires) { titre.remove(); grille.remove(); }
    });
  }

  if (typeof document$ !== "undefined") document$.subscribe(transformer);
  else document.addEventListener("DOMContentLoaded", transformer);
})();
