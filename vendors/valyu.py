from .base import VendorClient
from ..models import SearchRequest, SearchResult, Document

class ValyuClient(VendorClient):
    def search(self, req: SearchRequest) -> SearchResult:
        url = (self.cfg.base_url or "https://api.valyu.network") + "/v1/deepsearch"
        headers = {
            "x-api-key": self.cfg.api_key,
            "Content-Type": "application/json"
        }
        
        # Default to "all" search type unless specified
        payload = {
            "query": req.query,
            "max_num_results": req.top_k,
            "search_type": "all",  # Default: search web and proprietary sources
            **req.extra
        }
        
        data = self.http.post(url, headers=headers, json=payload)
        items = [Document(source="valyu", data=d) for d in data.get("results", [])]
        return SearchResult(
            vendor="valyu", 
            items=items, 
            next_page_token=None,  # No pagination in docs
            raw=data
        )
