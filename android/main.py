from pathlib import Path
import sys

# Allow importing shared_core when launched from the android/ directory.
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from kivy.app import App
from kivy.lang import Builder
from kivy.clock import Clock
from kivy.properties import StringProperty, ListProperty
from kivy.uix.boxlayout import BoxLayout

from shared_core.url_handler import clean_single_url, is_instagram_url, detect_instagram_type
from shared_core.quality_manager import options_for_source

KV = r"""
<RootUI>:
    orientation: "vertical"
    padding: "16dp"
    spacing: "10dp"

    Label:
        text: "MediaSaver"
        font_size: "25sp"
        size_hint_y: None
        height: "48dp"
        bold: True

    Label:
        text: "Android prototype — downloader engine is not connected yet."
        size_hint_y: None
        height: "42dp"
        color: .95, .65, .2, 1

    TextInput:
        id: url_input
        hint_text: "Paste YouTube or Instagram URL"
        multiline: False
        size_hint_y: None
        height: "48dp"

    Button:
        text: "Detect platform"
        size_hint_y: None
        height: "46dp"
        on_release: root.detect_url()

    Label:
        text: root.detected_text
        size_hint_y: None
        height: "38dp"

    Spinner:
        id: quality_spinner
        text: "Select quality"
        values: root.quality_values
        size_hint_y: None
        height: "48dp"

    TextInput:
        id: prefix_input
        hint_text: "Filename prefix (optional)"
        multiline: False
        size_hint_y: None
        height: "46dp"

    TextInput:
        id: custom_name_input
        hint_text: "Custom filename (optional)"
        multiline: False
        size_hint_y: None
        height: "46dp"

    Button:
        text: "Start download (not connected)"
        size_hint_y: None
        height: "50dp"
        on_release: root.not_ready()

    Label:
        text: root.status_text
        text_size: self.width, None
        halign: "left"
        valign: "top"
"""

class RootUI(BoxLayout):
    detected_text = StringProperty("No URL detected")
    status_text = StringProperty("Build and UI smoke-test scaffold.")
    quality_values = ListProperty(options_for_source(False))

    def detect_url(self):
        raw = self.ids.url_input.text.strip()
        if not raw:
            self.detected_text = "Paste a URL first."
            return
        cleaned = clean_single_url(raw)
        if is_instagram_url(cleaned):
            self.quality_values = options_for_source(True)
            self.detected_text = detect_instagram_type(cleaned) + " detected"
        else:
            self.quality_values = options_for_source(False)
            self.detected_text = "YouTube / other URL detected"
        self.status_text = "URL normalized. Actual download support is not connected."

    def not_ready(self):
        self.status_text = (
            "Download engine is not implemented in this scaffold. "
            "Next: validate yt-dlp and FFmpeg on Android."
        )

class MediaSaverAndroidApp(App):
    def build(self):
        Builder.load_string(KV)
        return RootUI()

if __name__ == "__main__":
    MediaSaverAndroidApp().run()
