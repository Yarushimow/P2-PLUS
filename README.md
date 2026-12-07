# P2-PLUS — Révisions EFREI

Site de révision (MkDocs Material) : https://yarushimow.github.io/P2-PLUS/

## Lancer en local

```bash
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
mkdocs serve        # → http://127.0.0.1:8000, rechargement automatique
```

## Organisation

```
docs/<catégorie>/<matière>/
├── index.md        page d'accueil de la matière
├── cours/          notes de cours (une page par chapitre)
├── td/             corrections de TD
└── fiches/         fiches de révision (_modele.md = modèle, non publié)
```

La navigation est générée depuis l'arborescence ; les fichiers `.pages` fixent
les titres et l'ordre. Les formules LaTeX s'écrivent `$...$` et `$$...$$`.
Admonitions disponibles : `!!! definition`, `!!! theoreme`, `!!! methode`, `!!! piege`,
`!!! analogie`.

Schémas SVG des cours de Champs EM : générés par `python outils/schemas_champs_em.py`
(numpy + matplotlib) dans `docs/physique-elec/champs-em/cours/_schemas/`, puis inclus avec
`--8<-- "docs/physique-elec/champs-em/cours/_schemas/<nom>.svg"`. Leurs couleurs suivent le thème.

## Semestres

Un bouton **S3 / S4** dans l'en-tête (et un sélecteur sur l'accueil et les pages de
catégorie) n'affiche que les matières du semestre choisi, dans les cartes comme
dans le menu de gauche, et change le thème : indigo / noir bleuté pour le S3,
émeraude / noir vert pour le S4 (`docs/stylesheets/theme.css`).

- Le semestre d'une matière se lit dans son code (3e caractère : `SM401P` → S4).
- Sur l'accueil et les pages de catégorie, chaque semestre est dans un
  `<div class="semestre-bloc" data-semestre-bloc="3|4" markdown>`.
- Sans choix du visiteur, le site s'ouvre sur le S3 avant `extra.debut_s4`
  (`mkdocs.yml`), sur le S4 après. Une page de matière passe le site sur son semestre.
- Agenda : les évaluations et le tableau ne montrent que le semestre choisi ; si son
  premier cours est à venir, il s'affiche en tête avec son compte à rebours.
- Code : `docs/javascripts/semestres.js` et le script du `<head>` dans `overrides/main.html`.

## Ajouter une matière

```bash
python ajouter_cours.py maths algebre-lineaire --titre "Algèbre linéaire" --code SM302P \
    --description "Espaces vectoriels, matrices, diagonalisation" --icone material-matrix
```

## PDF des profs

À ranger dans un dossier `pdf/` (n'importe où) : il est ignoré par git et exclu du site.

## Publication

Chaque push sur `main` déclenche `.github/workflows/deploy.yml`, qui construit le
site (`mkdocs build --strict`), optimise les images (`outils/optimiser_images.py` :
copies WebP plus légères et dimensions dans le HTML, sans toucher à `docs/`) et le
publie sur GitHub Pages.

## Section protégée (TP de Systèmes numériques)

Les TP sont chiffrés (AES-256-GCM, clé dérivée du mot de passe par PBKDF2) : le
dépôt ne contient aucune version lisible, et le mot de passe n'y figure nulle
part. Le site le demande et déchiffre dans le navigateur.

```bash
pip install cryptography
python outils/coffre.py ouvrir    # déchiffre vers prive/ (ignoré par git)
# … modifier ou ajouter des pages, PDF, fichiers .ms14 dans prive/systemes-numeriques-tp/ …
python outils/coffre.py fermer    # re-chiffre vers docs/…/tp/
```

Ne jamais ajouter de fichier lisible directement dans `docs/physique-elec/systemes-numeriques/tp/` :
la CI (`coffre.py verifier`) refuse le déploiement.

## Agenda et comptes à rebours

La page **Agenda** et l'encadré de chaque matière affichent le compte à rebours
des CE / DE et le nombre de séances restantes. Les données viennent de
`docs/data/calendrier.json`, généré par `outils/sync_calendrier.py` à partir du
flux iCal de l'emploi du temps Efrei.

- **Mise à jour automatique** : ajouter l'adresse iCal Efrei comme secret
  `EFREI_ICS_URL` (Settings → Secrets and variables → Actions). Le workflow la
  lit chaque nuit à 4 h UTC et à chaque push.
- **Mise à jour manuelle** : `EFREI_ICS_URL="https://…" python outils/sync_calendrier.py`
  (ou `--fichier emploi-du-temps.ics`), puis commit du JSON.
- Une matière est suivie dès que sa page contient
  `<div class="agenda-matiere" data-module="CODE"></div>` (ajouté
  automatiquement par `ajouter_cours.py`).
- Seuls le module, le type de séance, les horaires et les supports autorisés
  sont publiés (pas de salles ni d'enseignants).

## Index pour les IA (`llms.txt`)

À chaque `mkdocs build`, le hook `hooks/llms.py` génère automatiquement dans le site publié :

- `/llms.txt` : index général des matières (S3 / S4), leurs fiches et l'agenda ;
- `/<categorie>/<matiere>/llms.txt` et `/<categorie>/<matiere>/llms-full.txt` : plan détaillé et contenu complet par matière ;
- `/<chemin>/<page>.md` : version Markdown nettoyée de chaque page publique (formules LaTeX conservées, blocs « Version papier » résumés) ;
- `/agenda/llms.txt` : agenda lisible (évaluations à venir, supports autorisés, séances semaine par semaine).

Rien n'est à maintenir à la main ni commité dans `docs/` ; les TP chiffrés du coffre sont exclus.
Mode d'emploi pour Gemini, Claude, ChatGPT et NotebookLM : [docs/ia.md](docs/ia.md) (`/ia/` sur le site).
