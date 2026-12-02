"""
Fonction serverless Vercel : extrait les informations et les liens directs
d'une vidéo avec yt-dlp (sans rien télécharger côté serveur).

GET /api/info?url=<lien de la vidéo>
"""

import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

import yt_dlp


def _size(fmt):
    return fmt.get("filesize") or fmt.get("filesize_approx")


def _clean_formats(info):
    video, audio = [], []
    for f in info.get("formats") or []:
        url = f.get("url")
        proto = f.get("protocol") or ""
        # On ne garde que les liens téléchargeables directement (pas de HLS/DASH)
        if not url or "m3u8" in proto or "dash" in proto:
            continue
        vcodec, acodec = f.get("vcodec"), f.get("acodec")
        has_video = vcodec not in (None, "none")
        has_audio = acodec not in (None, "none")
        item = {
            "id": f.get("format_id"),
            "ext": f.get("ext"),
            "height": f.get("height"),
            "abr": f.get("abr"),
            "filesize": _size(f),
            "url": url,
        }
        if has_video and has_audio:
            video.append(item)
        elif has_audio and not has_video:
            audio.append(item)

    # Dédoublonnage par hauteur (meilleur fichier gardé), tri décroissant
    best_by_height = {}
    for v in video:
        key = v["height"] or 0
        if key not in best_by_height or (v["filesize"] or 0) > (best_by_height[key]["filesize"] or 0):
            best_by_height[key] = v
    video = sorted(best_by_height.values(), key=lambda v: v["height"] or 0, reverse=True)
    audio = sorted(audio, key=lambda a: a["abr"] or 0, reverse=True)[:3]

    # Cas des sites qui n'exposent qu'un seul lien (sans liste de formats)
    if not video and not audio and info.get("url"):
        video = [{
            "id": info.get("format_id"),
            "ext": info.get("ext"),
            "height": info.get("height"),
            "abr": None,
            "filesize": _size(info),
            "url": info["url"],
        }]
    return video, audio


def _subtitles(info):
    subs = []
    for source, auto in ((info.get("subtitles") or {}, False),
                         (info.get("automatic_captions") or {}, True)):
        for lang in ("fr", "en"):
            for track in source.get(lang) or []:
                if track.get("ext") in ("vtt", "srt") and track.get("url"):
                    subs.append({"lang": lang, "ext": track["ext"], "auto": auto, "url": track["url"]})
                    break
    return subs


def extract(url):
    opts = {"quiet": True, "no_warnings": True, "skip_download": True, "noplaylist": True}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    video, audio = _clean_formats(info)
    return {
        "title": info.get("title"),
        "uploader": info.get("uploader"),
        "duration": info.get("duration"),
        "view_count": info.get("view_count"),
        "upload_date": info.get("upload_date"),
        "thumbnail": info.get("thumbnail"),
        "extractor": info.get("extractor_key"),
        "video": video,
        "audio": audio,
        "subtitles": _subtitles(info),
    }


class handler(BaseHTTPRequestHandler):
    def _send(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        params = parse_qs(urlparse(self.path).query)
        url = (params.get("url") or [""])[0].strip()
        if not url.startswith(("http://", "https://")):
            return self._send(400, {"error": "URL invalide."})
        try:
            self._send(200, extract(url))
        except yt_dlp.utils.DownloadError as e:
            msg = str(e).replace("ERROR: ", "")
            if "confirm you" in msg and "bot" in msg:
                msg = ("YouTube bloque les serveurs d'hébergement (Vercel) et demande une connexion. "
                       "Les vidéos YouTube ne peuvent pas être analysées depuis ce site : "
                       "utilisez le script video_downloader.py sur votre ordinateur.")
            elif "logged-in" in msg or "login" in msg.lower():
                msg = "Ce site exige d'être connecté à un compte : la vidéo n'est pas accessible publiquement."
            self._send(422, {"error": msg[:400]})
        except Exception as e:  # noqa: BLE001
            self._send(500, {"error": f"Erreur interne : {e}"[:400]})
