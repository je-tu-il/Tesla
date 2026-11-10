from flask import Flask, render_template_string, send_from_directory, request
import os

app = Flask(__name__)

# Utilisez bien le format avec des slashes normaux ou le 'r' devant
VIDEO_FOLDER = r'E:\Reste\Upload'

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mes Vidéos Locales</title>
    <style>
        body { background-color: #121212; color: #ffffff; font-family: sans-serif; padding: 20px; margin: 0; }
        h1 { text-align: center; font-size: 24px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: 15px; margin-top: 20px; }
        .card { background: #1e1e1e; padding: 15px; border-radius: 8px; text-align: center; border: 1px solid #333; }
        a { color: #4da6ff; text-decoration: none; font-weight: bold; word-break: break-all; }
        a:hover { text-decoration: underline; }
        video { width: 100%; max-height: 400px; margin-bottom: 20px; border-radius: 8px; background: #000; display: block; margin-left: auto; margin-right: auto; }
        .subfolder { color: #888; font-size: 12px; margin-top: 5px; }
    </style>
</head>
<body>
    <h1>Lecteur de Vidéos du PC</h1>
    
    {% if current_video %}
    <div>
        <video controls autoplay>
            <source src="/watch/{{ current_video }}" type="video/mp4">
            Votre navigateur ne supporte pas la lecture vidéo.
        </video>
        <div style="text-align: center;"><a href="/">← Retour à la liste</a></div>
    </div>
    <hr style="border: 0; border-top: 1px solid #333; margin: 20px 0;">
    {% endif %}

    <div class="grid">
        {% for video in videos %}
        <div class="card">
            <a href="/?v={{ video }}">{{ video.split('/')[-1] }}</a>
            <div class="subfolder">{{ video }}</div>
        </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    files = []
    if os.path.exists(VIDEO_FOLDER):
        # Parcourt tous les sous-dossiers récursivement
        for root, dirs, filenames in os.walk(VIDEO_FOLDER):
            for f in filenames:
                if f.lower().endswith('.mp4'):
                    # Calcule le chemin relatif par rapport au dossier principal
                    rel_path = os.path.relpath(os.path.join(root, f), VIDEO_FOLDER)
                    # Normalise les slashes pour le web
                    files.append(rel_path.replace('\\', '/'))
    
    current_video = request.args.get('v')
    return render_template_string(HTML_TEMPLATE, videos=files, current_video=current_video)

@app.route('/watch/<path:filename>')
def watch(filename):
    return send_from_directory(VIDEO_FOLDER, filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)