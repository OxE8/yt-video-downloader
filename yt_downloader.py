#!/usr/bin/env python3
# language: Python 3.8+, target: Android (Termux), output: /sdcard/Download

import os
import sys

try:
    import yt_dlp
except ImportError:
    os.system("pip install yt-dlp -q")
    import yt_dlp

DOWNLOAD_DIR = "/sdcard/Download"

def ensure_dir(path: str) -> None:
    """Create directory if it doesn't exist."""
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
        print(f"[+] Created directory: {path}")
    else:
        print(f"[*] Directory exists: {path}")

def download_video(url: str, output_dir: str) -> None:
    ydl_opts = {
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": False,
        "no_warnings": False,
        "progress_hooks": [progress_hook],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        print(f"[*] Fetching info: {url}")
        info = ydl.extract_info(url, download=False)
        title = info.get("title", "Unknown")
        duration = info.get("duration", 0)
        print(f"[+] Title    : {title}")
        print(f"[+] Duration : {duration // 60}m {duration % 60}s")
        print(f"[*] Downloading to: {output_dir}")
        ydl.download([url])

def progress_hook(d: dict) -> None:
    if d["status"] == "downloading":
        percent = d.get("_percent_str", "?%").strip()
        speed   = d.get("_speed_str", "? KiB/s").strip()
        eta     = d.get("_eta_str", "?s").strip()
        print(f"\r[>] {percent} | Speed: {speed} | ETA: {eta}   ", end="", flush=True)
    elif d["status"] == "finished":
        print(f"\n[+] Download complete: {d['filename']}")

def main() -> None:
    ensure_dir(DOWNLOAD_DIR)

    if len(sys.argv) > 1:
        url = sys.argv[1].strip()
    else:
        url = input("YouTube URL: ").strip()

    if not url:
        print("[-] No URL provided. Exiting.")
        sys.exit(1)

    download_video(url, DOWNLOAD_DIR)

if __name__ == "__main__":
    main()
