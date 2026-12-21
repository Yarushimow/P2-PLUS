# Consignes pour les assistants IA — P2-PLUS

Ce dépôt contient le site de révisions **Révisions EFREI — P2-PLUS** (MkDocs Material),
publié sur GitHub Pages (`https://yarushimow.github.io/P2-PLUS/`).

## Organisation du dépôt

```
docs/<categorie>/<matiere>/
├── index.md        page d'accueil de la matière (contient data-module="CODE")
├── .pages          titre de la matière et ordre des sections
├── cours/          notes de cours (une page par chapitre)
├── td/             corrections de TD
├── fiches/         fiches de révision (_modele.md = modèle, non publié)
├── annales/        sujets et corrigés d'examens (optionnel)
└── tp/             travaux pratiques (optionnel)
```

Catégories existantes : `maths`, `physique-elec`, `informatique`.
Le semestre se lit dans le 3e caractère du code module (ex. `SM301P` → S3, `SM401P` → S4).

## Ajouter des documents (flux PDF → pages)

1. **PDF des profs** : les garder dans un dossier `pdf/` en local (ignoré par git et exclu du build). Ne jamais commiter de PDF de cours.
2. **Créer ou compléter les pages Markdown** dans le bon sous-dossier (`cours/`, `td/`, `fiches/`, `annales/`, `tp/`).
   - Formules LaTeX : `$...$` et `$$...$$`.
   - Admonitions disponibles : `!!! definition`, `!!! theoreme`, `!!! methode`, `!!! piege`, `!!! analogie`.
   - Pour les onglets « Version papier » (diapos ou pages scannées), utiliser le marqueur `<!-- papier: ... -->` et générer les images avec `python outils/version_papier.py <fichier.md>`.
3. **En-tête YAML obligatoire** sur chaque nouvelle page :
   ```yaml
   ---
   title: "Titre de la page"
   description: "Résumé en une ligne du contenu de la page."
   ---
   ```
   La `description` sert à la fois pour les index IA (`llms.txt`) et la balise meta du site.
4. **Navigation et plan du cours** :
   - Ajouter le nouveau fichier dans le `.pages` du sous-dossier concerné.
   - Mettre à jour le tableau **Plan du cours** dans `docs/<categorie>/<matiere>/index.md`.
5. **Nouvelle matière** : créer l'arborescence avec `python ajouter_cours.py <categorie> <slug> --titre "..." --code <CODE> --description "..." --semestre <3|4>` (cela ajoute automatiquement `<div class="agenda-matiere" data-module="CODE"></div>` et les cartes d'accueil).

## Index pour les IA (`llms.txt`) — NE PAS ÉDITER À LA MAIN

Les fichiers suivants sont **générés automatiquement à chaque `mkdocs build`** par `hooks/llms.py` (dans `site/`, jamais dans `docs/`) :

- `/llms.txt` (index général)
- `/<categorie>/<matiere>/llms.txt` et `/<categorie>/<matiere>/llms-full.txt`
- `/<chemin>/<page>.md` (copie Markdown nettoyée de chaque page publique)
- `/agenda/llms.txt`

**Ne jamais créer ni modifier ces fichiers à la main** : il n'y a rien à mettre à jour séparément quand tu ajoutes ou modifies une page.

De même, `/data/notions.json` (index des encadrés `definition`, `theoreme`, `methode`, `piege` et des
sections h2/h3 des matières, pour la recherche Ctrl+K) est généré à chaque build par `hooks/notions.py` :
un nouvel encadré ou une nouvelle section y apparaît tout seul.

## Agenda

Les dates de séances et d'évaluations viennent de `docs/data/calendrier.json`, généré par
`outils/sync_calendrier.py` (à partir du secret `EFREI_ICS_URL` en CI ou de `--fichier emploi-du-temps.ics` en local).
Ne jamais publier de noms d'enseignants ni de salles.

## Section protégée (coffre)

Les TP de Systèmes numériques (`docs/physique-elec/systemes-numeriques/tp/`) sont chiffrés via `outils/coffre.py`.
Ne jamais ajouter de fichier lisible directement dans ce dossier : la CI (`python outils/coffre.py verifier`) bloque le déploiement.

## Vérification avant commit

Toujours lancer avant de commiter :

```bash
mkdocs build --strict
```

Vérifier qu'il n'y a aucun avertissement et que la nouvelle page apparaît bien dans
`site/<categorie>/<matiere>/llms.txt`.

Rédiger les messages de commit en français, dans le style du dépôt (ex. `SM302 : chapitre 7 (Optimisation) et TD 7 corrigé`).
