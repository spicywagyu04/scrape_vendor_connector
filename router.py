from typing import Dict
from .config import LayerConfig, VendorConfig
from .http_client import HttpClient
from .vendors.base import VendorClient
from .vendors.exa import ExaClient
from .vendors.parallel import ParallelClient
from .vendors.valyu import ValyuClient
from .models import SearchRequest, SearchResult, CrawlRequest, ExtractRequest

VENDOR_MAP = {
    "exa": ExaClient,
    "parallel": ParallelClient,
    "valyu": ValyuClient,
}

class VendorRouter:
    def __init__(self, cfg: LayerConfig):
        self.cfg = cfg
        self.http = HttpClient(timeout_s=cfg.exa.timeout_s if cfg.exa else 15.0,
                               user_agent=cfg.user_agent)

    def _client(self, vendor: str) -> VendorClient:
        vendor = vendor.lower()
        if vendor not in VENDOR_MAP:
            raise ValueError(f"Unknown vendor '{vendor}'.")
        vc: VendorConfig = getattr(self.cfg, vendor)
        if not vc or not vc.api_key:
            raise ValueError(f"Missing API key/config for vendor '{vendor}'.")
        return VENDOR_MAP[vendor](vc, self.http)

    def search(self, vendor: str, req: SearchRequest) -> SearchResult:
        return self._client(vendor).search(req)

    def crawl(self, vendor: str, req: CrawlRequest):
        return self._client(vendor).crawl(req)

    def extract(self, vendor: str, req: ExtractRequest):
        return self._client(vendor).extract(req)
