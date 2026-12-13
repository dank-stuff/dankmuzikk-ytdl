from flask import Flask
import os
import signal
from yt_dlp import YoutubeDL
import shutil

DOWNLOAD_PATH = os.environ.get("BLOBS_DIR")
if DOWNLOAD_PATH is None or DOWNLOAD_PATH == "":
    print("Missing BLOBS_DIR suka")
    exit(1)

CHROME_COOKIES_FILE = os.environ.get("CHROME_COOKIES_FILE")
if CHROME_COOKIES_FILE is None or CHROME_COOKIES_FILE == "":
    print("Missing CHROME_COOKIES_FILE suka")
    exit(1)

MUZIKKX_DIR = f"{DOWNLOAD_PATH}/muzikkx"
PIX_DIR = f"{DOWNLOAD_PATH}/pix"

YT_ERROR = {
    0: "none",
    1: "age restriction",
    2: "video unavailable",
    3: "other youtube error",
}


def download_yt_song(id: str, audio_format: str = "mp3") -> int:
    try:
        ytdl = YoutubeDL({
            "cookies": CHROME_COOKIES_FILE,
            "remote_components": ["ejs:npm"],
            "js_runtimes": {"node": {}},
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": audio_format,
            }],
            "writethumbnail": True,
            "outtmpl": f"{MUZIKKX_DIR}/%(id)s.%(ext)s",
            "concurrent_fragment_downloads": 2,
            "no_overwrites": True,
        })
        ytdl.download("https://www.youtube.com/watch?v=" + id)
    except:
        return 3

    try:
        shutil.move(f"{MUZIKKX_DIR}/{id}.jpg", f"{PIX_DIR}/{id}.webp")
    except:
        pass
    try:
        shutil.move(f"{MUZIKKX_DIR}/{id}.webp", f"{PIX_DIR}/{id}.webp")
    except:
        pass
    try:
        shutil.move(f"{MUZIKKX_DIR}/{id}.png", f"{PIX_DIR}/{id}.webp")
    except:
        pass

    return 0


app = Flask(__name__)


# deprecated endpoint used by legacy DankMuzikk
@app.route("/download/<id>")
def handle_download_song(id):
    res = download_yt_song(id)
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


@app.route("/download/flac/<id>")
def handle_download_song_flac(id):
    res = download_yt_song(id, "flac")
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


@app.route("/download/mp3/<id>")
def handle_download_song_mp3(id):
    res = download_yt_song(id, "mp3")
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


@app.route("/download/ogg/<id>")
def handle_download_song_ogg(id):
    res = download_yt_song(id, "vorbis")
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


@app.route("/download/opus/<id>")
def handle_download_song_opus(id):
    res = download_yt_song(id, "opus")
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


@app.route("/download/aac/<id>")
def handle_download_song_aac(id):
    res = download_yt_song(id, "aac")
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


@app.route("/download/wav/<id>")
def handle_download_song_wav(id):
    res = download_yt_song(id, "wav")
    if res != 0:
        return {"error": YT_ERROR[res]}
    return {"msg": "woohoo"}


def close_server(arg1, arg2):
    print("signal shit", arg1, arg2)
    exit(0)


signal.signal(signal.SIGINT, close_server)
signal.signal(signal.SIGTERM, close_server)

if __name__ == '__main__':
    app.run(port=4321)
