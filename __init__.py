"""
Scrape Vendor Connector - A unified interface for web scraping/search API vendors.
"""

from .config import LayerConfig, VendorConfig
from .router import VendorRouter
from .models import SearchRequest, SearchResult, CrawlRequest, ExtractRequest, Document
from .errors import VendorError, AuthError, RateLimitError, BadRequestError, ServerError

__version__ = "0.1.0"

__all__ = [
    "LayerConfig",
    "VendorConfig",
    "VendorRouter",
    "SearchRequest",
    "SearchResult",
    "CrawlRequest",
    "ExtractRequest",
    "Document",
    "VendorError",
    "AuthError",
    "RateLimitError",
    "BadRequestError",
    "ServerError",
]

