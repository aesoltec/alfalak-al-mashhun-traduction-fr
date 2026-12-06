# Publication GitHub (accès par token)

## 1) Créer un token GitHub (lien direct)

Lien prérempli (token classique, scope repo) :

https://github.com/settings/tokens/new?scopes=repo&description=alfalak-mashhun-push

Après génération, copiez le token (il ne sera affiché qu’une fois).

## 2) Créer un dépôt public

Créez un dépôt **public** vide sur GitHub (sans README), par exemple :
- `alfalak-al-mashhun-traduction-fr`

## 3) Pousser le projet

Depuis ce dossier :

```bash
git remote add origin https://<TOKEN>@github.com/<COMPTE>/<REPO_PUBLIC>.git
git push -u origin main
```

Exemple :

```bash
git remote add origin https://github_pat_XXXX@github.com/moncompte/alfalak-al-mashhun-traduction-fr.git
git push -u origin main
```

## Contenu prêt à publier
- `traduction/` (40 tranches + `alfalak-complet.md`)
- `exports/alfalak-complet.docx`
- `exports/alfalak-complet.pdf`
- `README.md`, `CONVENTIONS.md`, `GLOSSAIRE.md`
