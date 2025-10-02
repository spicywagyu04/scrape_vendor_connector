from .base import VendorClient
from ..models import SearchRequest, SearchResult, Document

class ParallelClient(VendorClient):
    def search(self, req: SearchRequest) -> SearchResult:
        url = (self.cfg.base_url or "https://api.parallel.ai") + "/v1beta/search"
        headers = {
            "x-api-key": self.cfg.api_key,
            "Content-Type": "application/json"
        }
        
        payload = {
            "objective": req.query,
            "max_results": req.top_k,
            **req.extra
        }
        
        data = self.http.post(url, headers=headers, json=payload)
        items = [Document(source="parallel", data=d) for d in data.get("results", [])]
        return SearchResult(
            vendor="parallel", 
            items=items, 
            next_page_token=None,  # No pagination in docs
            raw=data
        )
