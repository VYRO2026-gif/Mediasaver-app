import re

def sanitize_filename_part(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|]+', "_", (name or "")).strip()

def parse_timestamp_to_seconds(value: str) -> float:
    value = (value or "").strip()
    if not value:
        raise ValueError("Timestamp is empty")
    parts = value.split(":")
    if len(parts) == 1:
        return float(parts[0])
    if len(parts) == 2:
        return int(parts[0]) * 60 + float(parts[1])
    if len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    raise ValueError("Use seconds, MM:SS or HH:MM:SS")
