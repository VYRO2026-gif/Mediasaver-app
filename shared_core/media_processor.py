"""
FFmpeg integration boundary.

A Windows ffmpeg.exe cannot be reused on Android. Supply and validate an
Android-compatible FFmpeg executable/integration before implementing processing.
"""

class MediaProcessorError(RuntimeError):
    pass

class MediaProcessor:
    def trim(self, input_path: str, start_seconds: float, end_seconds: float):
        raise NotImplementedError("Android FFmpeg integration is not configured.")

    def convert_to_mp3(self, input_path: str, bitrate: int):
        raise NotImplementedError("Android FFmpeg integration is not configured.")
