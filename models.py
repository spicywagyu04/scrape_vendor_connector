from typing import Any, Dict, List, Optional
from pydantic import BaseModel, HttpUrl, Field

class SearchRequest(BaseModel):
    query: str
    top_k: int = 10
    mode: Optional[str] = Field(default=None, description="e.g., 'snapshot'|'crawl'|'extract'")
    extra: Dict[str, Any] = {}

class Document(BaseModel):
    """Raw document from vendor - no normalization"""
    source: str  # 'exa' | 'parallel' | 'valyu'
    data: Dict[str, Any] = {}  # Raw vendor data
    
    def __getitem__(self, key):
        """Allow dict-like access: doc['title'] instead of doc.data['title']"""
        return self.data.get(key)
    
    def get(self, key, default=None):
        """Allow .get() access like a dict"""
        return self.data.get(key, default)

class SearchResult(BaseModel):
    vendor: str
    items: List[Document]
    next_page_token: Optional[str] = None
    raw: Dict[str, Any] = {}  # Full response from vendor

class CrawlRequest(BaseModel):
    urls: List[str]
    depth: int = 0
    extra: Dict[str, Any] = {}

class ExtractRequest(BaseModel):
    urls: List[str]
    format: str = "text"  # or "markdown", "html"
    extra: Dict[str, Any] = {}
