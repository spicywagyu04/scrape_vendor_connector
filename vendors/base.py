from abc import ABC, abstractmethod
from typing import Optional
from ..config import VendorConfig
from ..models import SearchRequest, SearchResult, CrawlRequest, ExtractRequest

class VendorClient(ABC):
    def __init__(self, cfg: VendorConfig, http_client):
        self.cfg = cfg
        self.http = http_client

    @abstractmethod
    def search(self, req: SearchRequest) -> SearchResult: ...

    # Optional capabilities; raise NotImplementedError if vendor lacks it
    def crawl(self, req: CrawlRequest):
        raise NotImplementedError

    def extract(self, req: ExtractRequest):
        raise NotImplementedError
