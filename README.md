# MediaSaver — Android + Desktop starter scaffold

This repository is a **starter scaffold**, not a finished Android downloader.
It separates reusable Python logic from platform-specific UI and provides a first Kivy APK build pipeline.

## Current status

- Shared URL and filename helpers: implemented.
- Android Kivy shell: implemented (UI prototype only).
- Desktop integration: instructions/placeholders only; copy your existing Windows app into `desktop/`.
- yt-dlp download engine: not yet wired into the Android UI.
- FFmpeg Android packaging: not configured.
- Android background service, cookies, notifications, storage picker and media history: not implemented yet.

Do not interpret a successful APK build as proof that YouTube/Instagram downloads or FFmpeg processing work on Android.

## Requirements for local Android builds

Recommended: Ubuntu 22.04/24.04 or WSL2 Ubuntu on Windows.

Install system packages (Ubuntu):
```bash
sudo apt update
sudo apt install -y git zip unzip openjdk-17-jdk python3 python3-pip \
  python3-venv build-essential autoconf libtool pkg-config \
  zlib1g-dev libncurses-dev cmake libffi-dev libssl-dev
```

Create an isolated Python environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install buildozer cython
```

Build the Kivy shell:
```bash
cd android
buildozer android debug
```

The first build downloads Android SDK/NDK components and can take a while.
The APK should appear in `android/bin/`.

### Windows note

Buildozer is not a native Windows build tool. Use WSL2 Ubuntu. Keep the repository inside the WSL filesystem (for example `~/projects/MediaSaver`) rather than `/mnt/c/...` for better build performance and fewer permission/path issues.

## GitHub Actions build

1. Create a GitHub repository and push this scaffold.
2. The workflow `.github/workflows/android-build.yml` runs on pushes to `main`/`master` and manual dispatch.
3. Open **Actions → Android APK Build**.
4. Download the `mediasaver-debug-apk` artifact after a successful run.

The workflow currently builds the Kivy shell only. It does not guarantee yt-dlp or FFmpeg compatibility.

## Before implementing downloads

First validate these separately on a real Android device:
1. `yt_dlp` imports inside the packaged APK.
2. A supported public test URL can be extracted/downloaded.
3. FFmpeg executable and required codecs work on the target Android ABI.
4. Downloads continue appropriately when the app is backgrounded or screen is locked.
5. Storage access works on the Android versions you intend to support.

Do not add `ffmpeg` to the Python requirements and assume it will provide a working Android executable. Android FFmpeg needs a compatible packaged binary or a proven Android integration.

## Project layout

```text
MediaSaver/
├── shared_core/             # platform-independent helpers and download logic
├── desktop/                 # existing Windows app belongs here
├── android/                 # Kivy app and Buildozer configuration
├── tests/
└── .github/workflows/       # CI build
```

## Desktop migration

Copy your current desktop Python file into `desktop/` (for example `desktop/main.py`).
Then gradually replace duplicate helper functions with imports from `shared_core`.
Keep Windows-only APIs such as `os.startfile`, Tkinter dialogs and browser cookie access inside `desktop/`.

## Legal and platform note

Only download content you own or have permission to download, and comply with the relevant platform terms and copyright law.
