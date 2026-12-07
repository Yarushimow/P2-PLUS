---
title: Utiliser avec une IA
icon: material/robot-happy-outline
description: Mode d'emploi pour lire les cours, fiches, TD et l'agenda P2-PLUS depuis Gemini, Claude, ChatGPT ou NotebookLM via llms.txt.
---

# :material-robot-happy-outline: Utiliser le site avec une IA

Le site publie automatiquement des fichiers texte pensés pour les assistants IA, sans aucune installation ni serveur à configurer. Ils sont régénérés à chaque mise à jour du site.

## Ce qui est disponible

- **Index général** : [`https://yarushimow.github.io/P2-PLUS/llms.txt`](https://yarushimow.github.io/P2-PLUS/llms.txt) — toutes les matières (S3 et S4), leurs fiches et le lien vers l'agenda.
- **Index par matière** : `/<categorie>/<matiere>/llms.txt` (ex. [`maths/probabilites/llms.txt`](https://yarushimow.github.io/P2-PLUS/maths/probabilites/llms.txt)) — fiche de la matière, prochaines évaluations et liste de toutes les pages.
- **Tout une matière en un seul fichier** : `/<categorie>/<matiere>/llms-full.txt` — pratique si l'IA n'ouvre qu'un ou deux liens.
- **Version Markdown de chaque page** : même chemin que la page, en `.md` (avec les formules LaTeX intactes).
- **Agenda lisible** : [`https://yarushimow.github.io/P2-PLUS/agenda/llms.txt`](https://yarushimow.github.io/P2-PLUS/agenda/llms.txt) — évaluations (CE / DE), supports autorisés et séances semaine par semaine.

## Prompt prêt à copier

```text
Utilise le site https://yarushimow.github.io/P2-PLUS/llms.txt : ouvre l'index, puis l'index de la matière concernée et les pages utiles avant de répondre ; cite les pages. Question : …
```

## Selon ton outil

- **Gemini** : colle le prompt (ou le lien `llms.txt`) directement dans la conversation. Pour ne plus avoir à le répéter, crée un **Gem** « Révisions P2-PLUS » avec ces instructions.
- **Claude** : active la recherche / consultation web, puis colle le prompt dans le chat, ou place les instructions dans un **Projet**.
- **ChatGPT** : même principe avec la recherche web activée (ou dans les instructions d'un GPT / Projet).
- **NotebookLM** : ajoute l'URL `llms-full.txt` de la matière voulue comme source *Site web* (si NotebookLM refuse de la récupérer directement, télécharge le fichier `llms-full.txt` et importe-le).

!!! note "Pages protégées"
    Les TP protégés par mot de passe (coffre chiffré) ne sont pas inclus dans les index ni dans les fichiers Markdown générés.
