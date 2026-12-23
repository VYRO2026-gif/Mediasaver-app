"""
Platform-neutral download-engine boundary.

Do not import yt-dlp at module import time yet: Android packaging compatibility
must be proven in a minimal APK first. The actual downloader will be added after
the prototype validation milestone.
"""

class DownloadEngineError(RuntimeError):
    pass

class DownloadEngine:
    def download(self, url: str, options: dict, progress_callback=None,
                 cancel_event=None):
        raise NotImplementedError(
            "Download engine is not connected yet. Validate yt-dlp on Android first."
        )
