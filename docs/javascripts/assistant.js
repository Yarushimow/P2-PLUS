// Assistant de révision IA : envoie la question au Space Hugging Face (projet IA-Assistant-Revision)
// et affiche la réponse. Emplacement reconnu : la page assistant.md (#assistant-question).
(() => {
  const SPACE = "Yarushimow/assistant-revision";   // le Space, au format propriétaire/nom
  const GRADIO = "https://cdn.jsdelivr.net/npm/@gradio/client/dist/index.min.js";
  const MARKED = "https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js";

  // marked (Markdown → HTML) n'est téléchargé qu'à la première question, pas sur chaque page du site
  let markedPret = null;
  function chargerMarked() {
    markedPret ??= window.marked ? Promise.resolve() : new Promise((ok, ko) => {
      const s = document.createElement("script");
      s.src = MARKED;
      s.onload = ok;
      s.onerror = () => { markedPret = null; ko(new Error("marked")); };
      document.head.appendChild(s);
    });
    return markedPret;
  }

  // Même idée pour le client Gradio : téléchargé (import dynamique) et connecté au Space
  // UNE seule fois, à la première question, puis réutilisé
  let connexion = null;
  function connecter() {
    connexion ??= import(GRADIO).then(({ Client }) => Client.connect(SPACE));
    connexion.catch(() => { connexion = null; });       // en cas d'échec, on réessaiera à la prochaine question
    return connexion;
  }

  async function poser() {
    const champ = document.getElementById("assistant-question");
    const zone = document.getElementById("assistant-resultat");
    const q = champ.value.trim();
    if (!q) return;                                       // question vide : on ne fait rien

    zone.innerHTML = "<p>⏳ Recherche dans tes fiches… (si l'assistant dormait, son réveil peut prendre une minute)</p>";

    // 1. Se connecter au Space (et charger marked en même temps)
    let client;
    try {
      [client] = await Promise.all([connecter(), chargerMarked()]);
    } catch (erreur) {
      zone.innerHTML = "<p class='assistant-erreur'>⚠️ Impossible de joindre l'assistant. Réessaie dans un instant.</p>";
      return;
    }

    try {
      // 2. Appeler la route /question ; la clé { q: ... } porte le nom du paramètre de question(q) en Python
      const resultat = await client.predict("/question", { q: q });
      const [reponse, sources] = resultat.data;           // les deux sorties de question() : [réponse, sources]

      // 3. Les deux sont en Markdown → HTML ; les sources sont vides si l'assistant n'a rien trouvé
      zone.innerHTML = marked.parse(reponse) + `<div class="assistant-sources">${marked.parse(sources)}</div>`;

    } catch (erreur) {
      // Une gr.Error côté Python (Gemini surchargé…) arrive ici avec son message
      zone.innerHTML = `<p class="assistant-erreur">⚠️ ${erreur.message || "L'assistant n'a pas pu répondre."}</p>`;
    }
  }

  // Appelée à CHAQUE affichage de page (navigation.instant)
  function initialiser() {
    const champ = document.getElementById("assistant-question");
    if (!champ) return;                                   // on n'est pas sur la page de l'assistant

    document.getElementById("assistant-bouton").addEventListener("click", poser);
    champ.addEventListener("keydown", (e) => {
      if (e.key === "Enter") poser();
    });
  }

  if (typeof document$ !== "undefined") document$.subscribe(initialiser);
  else document.addEventListener("DOMContentLoaded", initialiser);
})();