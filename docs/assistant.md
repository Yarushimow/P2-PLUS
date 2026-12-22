---
title: Assistant IA
icon: material/robot-outline
hide:
  - toc
---

# :material-robot-outline: Pose ta question à tes fiches

L'assistant cherche les passages les plus proches dans tes fiches, puis rédige
une réponse **uniquement à partir d'eux**. S'il ne trouve rien, il le dit.

<div class="assistant">
  <div class="assistant-zone">
    <input id="assistant-question" type="text" placeholder="Ex : Qu'est-ce qu'une bascule JK ?">
    <button id="assistant-bouton" class="md-button md-button--primary">Demander</button>
  </div>
  <div id="assistant-resultat"></div>
</div>

!!! info "Comment ça marche ?"
    L'assistant tourne sur [Hugging Face](https://huggingface.co/spaces/Yarushimow/assistant-revision) :
    recherche sémantique dans mes fiches (e5), puis rédaction par Gemini. Il s'endort quand
    personne ne l'utilise : la première question peut prendre une minute.
    Code source : [IA-Assistant-Revision](https://github.com/Yarushimow/IA-Assistant-Revision).