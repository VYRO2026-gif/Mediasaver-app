YOUTUBE_QUALITY_OPTIONS = [
    "Best Quality (Auto Max)",
    "4K (2160p) MP4",
    "2K (1440p) MP4",
    "1080p (Full HD) MP4",
    "720p (HD) MP4",
    "480p MP4",
    "Edit-Ready 1080p (H.264 + AAC)",
    "Audio Only - MP3 (320kbps)",
    "Audio Only - MP3 (192kbps)",
    "Audio Only - Best Quality (M4A/Opus)",
]

INSTAGRAM_OPTIONS = [
    "Reel / Post / Story - Best Media",
    "Reel / Post / Story - MP4 Video",
    "Edit-Ready MP4 (H.264 + AAC)",
    "Audio Only - MP3 (320kbps)",
]

def options_for_source(is_instagram: bool):
    return INSTAGRAM_OPTIONS if is_instagram else YOUTUBE_QUALITY_OPTIONS
