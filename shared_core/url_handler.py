from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def is_instagram_url(url: str) -> bool:
    value = (url or "").strip().lower()
    return "instagram.com" in value or "instagr.am" in value

def detect_instagram_type(url: str) -> str:
    path = urlparse((url or "").strip()).path.lower()
    if "/stories/" in path:
        return "Instagram Story"
    if "/reel/" in path or "/reels/" in path:
        return "Instagram Reel"
    if "/p/" in path or "/tv/" in path:
        return "Instagram Post"
    return "Instagram Media"

def clean_single_url(raw_url: str) -> str:
    raw_url = (raw_url or "").strip()
    try:
        parsed = urlparse(raw_url)
        if not parsed.scheme or not parsed.netloc:
            return raw_url
        qs = parse_qs(parsed.query, keep_blank_values=True)
        for key in ("list", "index", "start_radio", "rv", "t", "pp", "si",
                    "igshid", "utm_source", "utm_medium"):
            qs.pop(key, None)
        new_query = urlencode({k: v[0] for k, v in qs.items() if v})
        return urlunparse((parsed.scheme, parsed.netloc, parsed.path,
                           parsed.params, new_query, ""))
    except Exception:
        return raw_url
