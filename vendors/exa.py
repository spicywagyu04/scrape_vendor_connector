from typing import Dict, Any, List
from .base import VendorClient
from ..models import SearchRequest, SearchResult, Document

class ExaClient(VendorClient):
    def search(self, req: SearchRequest) -> SearchResult:
        url = (self.cfg.base_url or "https://api.exa.ai") + "/search"
        headers = {
            "x-api-key": self.cfg.api_key,
            "Content-Type": "application/json"
        }
        payload = {
            "query": req.query,
            "numResults": req.top_k,
            **req.extra,
        }
        data = self.http.post(url, headers=headers, json=payload)
        items = [Document(source="exa", data=d) for d in data.get("results", [])]
        return SearchResult(vendor="exa", items=items, next_page_token=None, raw=data)
