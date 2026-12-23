import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from shared_core.url_handler import is_instagram_url, detect_instagram_type, clean_single_url
from shared_core.filename_manager import sanitize_filename_part, parse_timestamp_to_seconds

def test_instagram_detection():
    assert is_instagram_url("https://www.instagram.com/reel/abc/")
    assert detect_instagram_type("https://www.instagram.com/reel/abc/") == "Instagram Reel"

def test_clean_single_url():
    assert "list=" not in clean_single_url("https://youtube.com/watch?v=abc&list=xyz")

def test_filename_and_time():
    assert sanitize_filename_part("a:b") == "a_b"
    assert parse_timestamp_to_seconds("01:10") == 70
