# 🚗 Tesla Video Streamer (Tesla)

> **Serveur web local de streaming vidéo pour navigateur de bord Tesla (et appareils mobiles Wi-Fi).**  
> Permet de lire et regarder des vidéos stockées sur votre PC directement sur l'écran tactile d'une Tesla lorsque le véhicule est connecté au même réseau Wi-Fi local (ou partage de connexion 4G/5G).

---

## 🎯 Fonctionnement & Cas d'Usage

1. **Diffusion Locale Sans Cloud** :
   - Le script lance un serveur web Flask écoutant sur toutes les interfaces réseau (`0.0.0.0:5000`).
   - Il explore récursivement le dossier des vidéos (`VIDEO_FOLDER`, par défaut `E:\Reste\Upload`) et répertorie automatiquement tous les fichiers `.mp4`.
2. **Interface Adaptée à l'Écran Tesla** :
   - Thème sombre épuré (OLED friendly) minimisant l'éblouissement nocturne.
   - Grille de cartes vidéo tactile réactive avec retour à la liste en 1 clic.
   - Lecteur natif HTML5 avec lecture automatique (`autoplay`) et contrôles tactiles intégrés.

---

## 🏗️ Structure du Projet

```
Tesla/
├── Script.py                  # Serveur Flask et template HTML intégré
└── README.md                  # Documentation technique
```

---

## 🛠️ Stack Technique

- **Langage** : Python 3.8+ (validé sous Python 3.13)
- **Framework Web** : Flask (`Flask`, `render_template_string`, `send_from_directory`)
- **Frontend** : HTML5 / CSS3 Dark Mode intégré

---

## 🚀 Installation & Utilisation

### 1. Installation des dépendances
```bash
pip install flask
```

### 2. Configuration du dossier vidéo
Par défaut, le script lit les vidéos dans `E:\Reste\Upload`.
Vous pouvez modifier la variable `VIDEO_FOLDER` à la ligne 7 de `Script.py` pour pointer vers votre dossier de films/séries.

### 3. Lancement du serveur
```bash
cd "e:\Reste\PROJET_PERSO\Tesla"
python Script.py
```

### 4. Connexion depuis la Tesla
1. Connectez la Tesla au réseau Wi-Fi de votre domicile (ou au point d'accès Wi-Fi de votre ordinateur / smartphone).
2. Repérez l'adresse IP locale de votre ordinateur (ex: `192.168.1.50` via la commande `ipconfig` sous Windows).
3. Ouvrez le navigateur web intégré de la Tesla et saisissez l'adresse :
   ```text
   http://192.168.1.50:5000
   ```
4. Sélectionnez votre vidéo et profitez de la lecture plein écran.

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| `py_compile Script.py` | ✅ Validé | Syntaxe 100% conforme sous Python 3.13 |
| Parcours récursif `os.walk` | ✅ Validé | Prise en charge des sous-dossiers et normalisation des chemins |

---

## ⚠️ Points d'Attention & Sécurité

1. **Pare-feu Windows** : Lors du premier lancement, Windows Defender demandera d'autoriser Python à communiquer sur le réseau privé. Accepter impérativement pour que la Tesla puisse s'y connecter.
2. **Codec Vidéo** : Le navigateur Tesla prend parfaitement en charge le conteneur MP4 encodé en H.264 (AVC) et audio AAC. Les formats MKV ou codecs HEVC (H.265) peuvent nécessiter une conversion préalable.

---

## 🤖 Guide de Reprise pour une IA

Si vous devez faire évoluer ce serveur :
1. **Dossier Configurable par Argument CLI** :
   - Remplacer le chemin en dur par `argparse` ou variable d'environnement `os.environ.get('VIDEO_FOLDER', ...)` avec fallback sur le répertoire courant.
2. **Transcodage à la Volée (On-the-fly Transcoding)** :
   - Intégrer FFmpeg pour transcoder dynamiquement les formats non supportés (MKV, AVI) en flux H.264 compatible Tesla.
3. **Miniatures / Posters Vidéo** :
   - Générer automatiquement une miniature `.jpg` à 10% du début de chaque vidéo pour enrichir la grille visuelle.
