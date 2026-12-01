# 🎬 Badr Download Video

## 🌐 Version site web (Vercel)

- `index.html` : l'interface web
- `api/info.py` : fonction serverless Python qui utilise yt-dlp pour extraire les infos et les liens directs (rien n'est téléchargé sur le serveur, le navigateur télécharge directement depuis la source)
- `requirements.txt` / `vercel.json` : configuration Vercel

Déployer : `npx vercel --prod`

Limites : pas de conversion MP3 (pas de ffmpeg sur Vercel) ; YouTube n'est pas téléchargeable depuis le site (liens verrouillés sur l'IP du serveur). Pour YouTube, utilisez le script en ligne de commande ci-dessous.

## 💻 Version ligne de commande

🔧 Installation et configuration
1. Prérequis
bash# Installer Python (si pas déjà installé)
# Puis installer yt-dlp
pip install yt-dlp

# Optionnel : pour la conversion audio
pip install ffmpeg-python
2. Sauvegarder le script

Copiez le code dans un fichier nommé video_downloader.py
Placez-le dans un dossier de votre choix

📁 Extensions de fichiers supportées
Le script peut télécharger et convertir vers ces formats :
Vidéos :

.mp4 (par défaut, le plus commun)
.mkv (haute qualité)
.webm (format web)
.avi (ancien format)
.mov (Apple)
.flv (Flash)
.3gp (mobile)

Audio :

.mp3 (avec -a, le plus commun)
.m4a (qualité élevée)
.opus (compression moderne)
.wav (sans compression)

Sous-titres :

.srt (SubRip)
.vtt (WebVTT)
.ass (Advanced SubStation)

🚀 Utilisation pratique
Méthode 1 : Ligne de commande
bash# Ouvrir le terminal/cmd dans le dossier du script
cd C:\chemin\vers\votre\script

# Télécharger une vidéo YouTube
python video_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Télécharger en MP3
python video_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -a

# Télécharger en 720p avec sous-titres
python video_downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -q 720p -s

🗂️ Structure des fichiers téléchargés
Après téléchargement, vous aurez cette structure :
📁 downloads/
├── 📄 Ma Super Vidéo.mp4          # Vidéo principale
├── 🎵 Ma Super Vidéo.mp3          # Si audio seulement
├── 📝 Ma Super Vidéo.fr.srt       # Sous-titres français
├── 📝 Ma Super Vidéo.en.srt       # Sous-titres anglais
└── 📝 Ma Super Vidéo.description  # Description (optionnel)

⚠️ Points importantes
Extensions automatiques :

Le script choisit automatiquement la meilleure extension selon la source
YouTube → .mp4 ou .webm
TikTok → .mp4
Twitter → .mp4
Audio → .mp3 (conversion automatique)

Compatibilité :

Windows : Double-clic sur le fichier .py
Mac/Linux : python3 video_downloader.py
Android : Utilisez Termux + Python

Qualité recommandée :

720p : Bon compromis taille/qualité
480p : Pour économiser l'espace
best : Meilleure qualité (parfois très gros fichiers)