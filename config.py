from dataclasses import dataclass
from typing import Optional

@dataclass
class VendorConfig:
    api_key: str
    base_url: Optional[str] = None
    timeout_s: float = 15.0
    max_retries: int = 3

@dataclass
class LayerConfig:
    exa: Optional[VendorConfig] = None
    parallel: Optional[VendorConfig] = None
    valyu: Optional[VendorConfig] = None
    user_agent: str = "scrape-layer/0.1"
