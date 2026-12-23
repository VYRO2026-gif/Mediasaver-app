from dataclasses import dataclass
from typing import Optional

@dataclass
class DownloadProgress:
    status: str
    downloaded_bytes: int = 0
    total_bytes: Optional[int] = None
    speed_bytes_per_second: Optional[float] = None
    filename: Optional[str] = None
