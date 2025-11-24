# Mon Portfolio (Flask)

Ceci est un scaffold minimal pour un portfolio dynamique en Flask.

Prerequis:

- Python 3.8+

Installation locale:

```bash
cd mon_portfolio
python3 -m venv venv
source venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r requirements.txt
export FLASK_APP=app.py
flask run
```

Le dossier `content/projects` contient des fichiers Markdown pour les projets.

Déploiement:

- Pousser sur un dépôt GitHub. Pour un site dynamique, utiliser GitHub Actions pour déployer vers Render, Heroku ou un service similaire. Pour un site statique, on peut "geler" l'app (Frozen-Flask) et déployer sur GitHub Pages.
