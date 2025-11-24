from flask import Flask, render_template, abort, request, redirect, url_for, flash
import os
from markdown import markdown
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'dev-secret')

CONTENT_DIR = Path(__file__).parent / 'content' / 'projects'

def list_projects():
    projects = []
    if CONTENT_DIR.exists():
        for p in sorted(CONTENT_DIR.glob('*.md')):
            with open(p, 'r', encoding='utf-8') as f:
                text = f.read()
            title = None
            for line in text.splitlines():
                if line.strip().startswith('# '):
                    title = line.strip()[2:]
                    break
            if not title:
                title = p.stem.replace('-', ' ').title()
            excerpt = '\n'.join(text.splitlines()[1:5])
            projects.append({'slug': p.stem, 'title': title, 'excerpt': markdown(excerpt)})
    return projects

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/projects')
def projects():
    projects = list_projects()
    return render_template('projects.html', projects=projects)

@app.route('/projects/<slug>')
def project(slug):
    p = CONTENT_DIR / f'{slug}.md'
    if not p.exists():
        abort(404)
    text = p.read_text(encoding='utf-8')
    html = markdown(text)
    title = None
    for line in text.splitlines():
        if line.strip().startswith('# '):
            title = line.strip()[2:]
            break
    if not title:
        title = slug.replace('-', ' ').title()
    return render_template('project.html', content=html, title=title)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET','POST'])
def contact():
    if request.method=='POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        # Log to console for now; configure SendGrid later if desired
        print(f'Contact message from {name} <{email}>: {message}')
        flash('Message envoyé — merci !', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
