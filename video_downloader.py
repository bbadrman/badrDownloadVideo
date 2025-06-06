#!/usr/bin/env python3 create par badr bechtioui
"""
Version interactive simplifiée du téléchargeur de vidéos
"""

import os
import sys
from pathlib import Path

try:
    import yt_dlp
except ImportError:
    print("❌ yt-dlp n'est pas installé.")
    print("Installez-le avec: pip install yt-dlp")
    input("Appuyez sur Entrée pour fermer...")
    sys.exit(1)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def download_video():
    clear_screen()
    print("🎬 BADR DOWNLOD VIDEO")
    print("=" * 40)
    
    # Demander l'URL
    url = input("🔗 Collez l'URL de la vidéo: ").strip()
    if not url:
        print("❌ URL vide!")
        return
    
    # Demander le type de téléchargement
    print("\n📋 Type de téléchargement:")
    print("1. Vidéo complète (MP4)")
    print("2. Audio seulement (MP3)")
    print("3. Vidéo + sous-titres")
    print("4. Informations seulement")
    
    choice = input("\nChoisissez (1-4): ").strip()
    
    # Demander la qualité pour vidéo
    quality = "best"
    if choice in ["1", "3"]:
        print("\n🎥 Qualité vidéo:")
        print("1. Meilleure qualité disponible")
        print("2. 720p (HD)")
        print("3. 480p (SD)")
        
        qual_choice = input("Choisissez (1-3): ").strip()
        if qual_choice == "2":
            quality = "720p"
        elif qual_choice == "3":
            quality = "480p"
    
    # Créer le dossier de téléchargement
    download_folder = Path("./downloads")
    download_folder.mkdir(exist_ok=True)
    
    # Configuration yt-dlp
    ydl_opts = {
        'outtmpl': str(download_folder / '%(title)s.%(ext)s'),
        'ignoreerrors': True,
    }
    
    # Configuration selon le choix
    if choice == "1":  # Vidéo complète
        if quality == "best":
            ydl_opts['format'] = 'best[height<=1080]'
        else:
            ydl_opts['format'] = f'best[height<={quality[:-1]}]'
            
    elif choice == "2":  # Audio seulement
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
        
    elif choice == "3":  # Vidéo + sous-titres
        ydl_opts.update({
            'format': f'best[height<={quality[:-1] if quality != "best" else "1080"}]',
            'writesubtitles': True,
            'writeautomaticsub': True,
            'subtitleslangs': ['fr', 'en'],
        })
        
    elif choice == "4":  # Informations seulement
        try:
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                print("\n🔍 Extraction des informations...")
                info = ydl.extract_info(url, download=False)
                
                print(f"\n📝 Titre: {info.get('title', 'N/A')}")
                print(f"👤 Auteur: {info.get('uploader', 'N/A')}")
                duration = info.get('duration', 0)
                if duration:
                    print(f"⏱️  Durée: {duration // 60}:{duration % 60:02d}")
                print(f"👀 Vues: {info.get('view_count', 'N/A')}")
                print(f"📅 Date: {info.get('upload_date', 'N/A')}")
                
                # Formats disponibles
                if 'formats' in info:
                    print(f"\n🎥 Formats disponibles:")
                    video_formats = [f for f in info['formats'] if f.get('height')]
                    for fmt in video_formats[-5:]:
                        height = fmt.get('height', 'audio')
                        ext = fmt.get('ext', 'unknown')
                        filesize = fmt.get('filesize', 0)
                        size_mb = f"{filesize / (1024*1024):.1f}MB" if filesize else "?"
                        print(f"  - {height}p ({ext}) - {size_mb}")
                        
        except Exception as e:
            print(f"❌ Erreur: {str(e)}")
        
        input("\nAppuyez sur Entrée pour continuer...")
        return
    
    # Téléchargement
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\n🚀 Téléchargement en cours...")
            print(f"📁 Destination: {download_folder.absolute()}")
            
            # Informations de la vidéo
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Titre inconnu')[:50]
            print(f"🎬 {title}...")
            
            # Télécharger
            ydl.download([url])
            print("\n✅ Téléchargement terminé!")
            print(f"📂 Fichier sauvé dans: {download_folder.absolute()}")
            
    except Exception as e:
        print(f"\n❌ Erreur lors du téléchargement: {str(e)}")
    
    input("\nAppuyez sur Entrée pour continuer...")

def main():
    while True:
        clear_screen()
        print("🎬 BADR DOWNLOD VIDEO")
        print("=" * 40)
        print("\nPlatformes supportées:")
        print("• YouTube, YouTube Music")
        print("• TikTok, Instagram")
        print("• Twitter/X, Facebook")
        print("• Vimeo, Dailymotion")
        print("• Et plus de 1000 autres sites!")
        print("\n" + "=" * 40)
        
        print("\n📋 MENU:")
        print("1. Télécharger une vidéo")
        print("2. Aide et extensions")
        print("3. Quitter")
        
        choice = input("\nChoisissez une option (1-3): ").strip()
        
        if choice == "1":
            download_video()
        elif choice == "2":
            clear_screen()
            print("📖 AIDE - EXTENSIONS DE FICHIERS")
            print("=" * 40)
            print("\n🎥 FORMATS VIDÉO:")
            print("• .mp4 (recommandé - compatible partout)")
            print("• .mkv (haute qualité)")
            print("• .webm (format web)")
            print("• .avi (ancien format)")
            
            print("\n🎵 FORMATS AUDIO:")
            print("• .mp3 (recommandé - 192kbps)")
            print("• .m4a (qualité supérieure)")
            print("• .opus (compression moderne)")
            
            print("\n📝 SOUS-TITRES:")
            print("• .srt (SubRip - compatible partout)")
            print("• .vtt (WebVTT)")
            print("• .ass (Advanced SubStation)")
            
            print("\n🌐 SITES SUPPORTÉS:")
            print("• YouTube (vidéos, playlists, lives)")
            print("• TikTok, Instagram Reels")
            print("• Twitter/X, Facebook")
            print("• Twitch (VODs)")
            print("• Plus de 1000 autres sites!")
            
            print("\n💡 CONSEILS:")
            print("• Respectez les droits d'auteur")
            print("• Vérifiez l'espace disque disponible")
            print("• Les gros fichiers prennent plus de temps")
            
            input("\nAppuyez sur Entrée pour retourner au menu...")
        elif choice == "3":
            print("\n👋 Au revoir!")
            break
        else:
            print("❌ Choix invalide!")
            input("BADR vous remercie, Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    main()