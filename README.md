# yt-android-downloader

> **Python script to download YouTube videos directly to `/sdcard/Download` on Android via Termux — auto-creates the folder if missing.**

---

## Features

- YouTube URL input করলে সরাসরি `/sdcard/Download` এ MP4 নামিয়ে দেয়
- Folder না থাকলে automatically create করে
- Best available MP4 quality auto-select করে
- Real-time progress — percent, speed, ETA দেখায়
- Argument বা interactive input দুভাবেই চলে
- `yt-dlp` না থাকলে auto-install করে নেয়

---

## Requirements

| Dependency | Version |
|---|---|
| Python | 3.8+ |
| yt-dlp | latest (auto-installs) |
| Termux | Any recent build |
| Storage permission | Required |

---

## Setup (Termux)

```bash
# Step 1 — Termux storage permission দাও
termux-setup-storage

# Step 2 — Python আর pip install করো
pkg update && pkg install python -y

# Step 3 — yt-dlp install করো
pip install yt-dlp

# Step 4 — script নামাও
git clone https://github.com/YOUR_USERNAME/yt-android-downloader
cd yt-android-downloader
```

---

## Usage

**Interactive mode:**
```bash
python yt_downloader.py
# তারপর URL paste করো
```

**Direct argument:**
```bash
python yt_downloader.py "https://www.youtube.com/watch?v=XXXXXXXXX"
```

**Output example:**
```
[*] Directory exists: /sdcard/Download
[*] Fetching info: https://youtube.com/watch?v=...
[+] Title    : Video Title Here
[+] Duration : 10m 32s
[*] Downloading to: /sdcard/Download
[>] 67.3% | Speed: 2.14 MiB/s | ETA: 12s
[+] Download complete: /sdcard/Download/Video Title Here.mp4
```

---

## How It Works

```
URL Input
   │
   ▼
yt-dlp extract_info()  ←── metadata fetch (title, duration, formats)
   │
   ▼
Format Selection
   └── bestvideo[ext=mp4] + bestaudio[ext=m4a]
       fallback → best[ext=mp4]
       fallback → best available
   │
   ▼
os.makedirs() ←── /sdcard/Download না থাকলে create
   │
   ▼
yt_dlp.download() ←── progress hook সহ
   │
   ▼
/sdcard/Download/VideoTitle.mp4
```

---

## File Structure

```
yt-android-downloader/
├── yt_downloader.py    # main script
└── README.md
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `Permission denied: /sdcard/Download` | `termux-setup-storage` রান করো |
| `yt-dlp not found` | `pip install yt-dlp` |
| `Merge requires ffmpeg` | `pkg install ffmpeg -y` |
| Video unavailable / age restricted | `yt-dlp --cookies-from-browser chrome URL` দিয়ে manually চালাও |
| Slow download | `yt-dlp` latest version চেক করো — `pip install -U yt-dlp` |

---

## Notes

- Playlist download করতে `"noplaylist": True` → `False` করো `yt_downloader.py` এ
- Audio only চাইলে format `"bestaudio/best"` করো এবং `"postprocessors"` এ ffmpeg MP3 converter যোগ করো
- `/sdcard/Download` বদলাতে চাইলে script এর `DOWNLOAD_DIR` variable পরিবর্তন করো

---

## Disclaimer

This tool uses `yt-dlp`, an open-source project. Download only content you have the right to download. Respect YouTube's Terms of Service.
