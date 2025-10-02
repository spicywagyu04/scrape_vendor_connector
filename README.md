# Scrape Vendor Connector

A unified Python interface for multiple web search and scraping API vendors. Switch between vendors seamlessly without changing your code.

## Supported Vendors

| Vendor | Search | Status | Notes |
|--------|--------|--------|-------|
| **Exa** | ✅ | Production | Neural & keyword search, content extraction |
| **Parallel AI** | ✅ | Production | Natural language search with pro processor |
| **Valyu** | ✅ | Production | Multi-source deep search (web, research, financial) |

## Installation

```bash
# Clone or download this repository
cd scrape_vendor_connector

# Install dependencies
pip install -r requirements.txt
```

### Requirements

- Python 3.11+
- `httpx>=0.24.0`
- `pydantic>=2.0.0`
- `python-dotenv>=1.0.0`

## Quick Start

### 1. Set Up API Keys

Create a `.env` file in the project root:

```bash
# .env
EXA_API_KEY=your-exa-api-key-here
PARALLEL_API_KEY=your-parallel-api-key-here
VALYU_API_KEY=your-valyu-api-key-here
```

### 2. Configure the Layer

```python
import os
from dotenv import load_dotenv

load_dotenv()

from scrape_vendor_connector.config import LayerConfig, VendorConfig
from scrape_vendor_connector.router import VendorRouter
from scrape_vendor_connector.models import SearchRequest

# Configure vendors
config = LayerConfig(
    exa=VendorConfig(api_key=os.getenv("EXA_API_KEY")),
    parallel=VendorConfig(api_key=os.getenv("PARALLEL_API_KEY")),
    valyu=VendorConfig(api_key=os.getenv("VALYU_API_KEY")),
)

# Create router
router = VendorRouter(config)
```

### 3. Search

```python
# Search with any vendor - just change the name!
result = router.search("exa", SearchRequest(query="AI research papers", top_k=5))

# Print results
for doc in result.items:
    print(f"Title: {doc.get('title')}")
    print(f"URL: {doc.get('url')}")
    print(f"Source: {doc.source}")
    print()
```

## Configuration Options

### VendorConfig

Configure individual vendors with these options:

```python
VendorConfig(
    api_key="your-api-key",           # Required
    base_url=None,                     # Optional: custom endpoint URL
    timeout_s=15.0,                    # Optional: request timeout in seconds
    max_retries=3                      # Optional: max retry attempts
)
```

### LayerConfig

Configure the entire layer:

```python
LayerConfig(
    exa=VendorConfig(...),             # Optional: Exa configuration
    parallel=VendorConfig(...),        # Optional: Parallel AI configuration
    valyu=VendorConfig(...),           # Optional: Valyu configuration
    user_agent="scrape-layer/0.1"      # Optional: custom user agent
)
```

You only need to configure the vendors you plan to use.

## Search API

### Basic Search

```python
from scrape_vendor_connector.models import SearchRequest

result = router.search(
    vendor="exa",                      # Required: "exa" | "parallel" | "valyu"
    req=SearchRequest(
        query="your search query",     # Required
        top_k=10                        # Optional: number of results (default: 10)
    )
)
```

### Response Format

```python
# SearchResult
result.vendor           # str: vendor name
result.items            # List[Document]: search results
result.raw              # dict: full raw response from vendor
result.next_page_token  # Optional[str]: pagination token (if supported)

# Document (each result)
doc.source              # str: vendor name ("exa", "parallel", or "valyu")
doc.data                # dict: raw result data from vendor
doc.get('field_name')   # Access any field from vendor response
doc['field_name']       # Alternative dict-like access
```

### Advanced Search with Vendor-Specific Parameters

Each vendor supports unique features via the `extra` parameter:

#### Exa - Content Extraction & Highlights

```python
result = router.search("exa", SearchRequest(
    query="AI ethics",
    top_k=5,
    extra={
        "text": True,                   # Get full content
        "type": "neural",               # "neural" | "keyword" | "auto"
        "highlights": {
            "numSentences": 1,
            "highlightsPerUrl": 2,
            "query": "key findings"
        }
    }
))
```

#### Parallel AI - Processor & Search Queries

```python
result = router.search("parallel", SearchRequest(
    query="quantum computing",
    top_k=5,
    extra={
        "processor": "pro",              # "base" | "pro"
        "search_queries": [              # Traditional keyword queries
            "quantum computing applications",
            "quantum algorithms"
        ]
    }
))
```

#### Valyu - Multi-Source Deep Search

```python
result = router.search("valyu", SearchRequest(
    query="renewable energy trends",
    top_k=5,
    extra={
        "fast_mode": True,               # Enable fast mode
        "search_type": "all",            # "all" | "web" | "proprietary"
        "response_length": "short",      # "short" | "medium" | "large" | "max"
        "is_tool_call": True             # Optimize for AI agents
    }
))
```

## Accessing Vendor-Specific Fields

Since no normalization is applied, you access fields directly from each vendor:

### Exa Fields

```python
doc.get('title')
doc.get('url')
doc.get('text')           # Full content (if text=True)
doc.get('publishedDate')
doc.get('highlights')     # List of highlights
doc.get('summary')
```

### Parallel AI Fields

```python
doc.get('title')
doc.get('url')
doc.get('excerpts')       # List of text excerpts
```

### Valyu Fields

```python
doc.get('title')
doc.get('url')
doc.get('content')
doc.get('description')
doc.get('relevance_score')
doc.get('publication_date')
doc.get('source_type')    # 'website' | 'paper' | 'data' | etc.
```

## Examples

### Example 1: Simple Search

```python
result = router.search("exa", SearchRequest(query="Python tutorials", top_k=5))

for i, doc in enumerate(result.items, 1):
    print(f"[{i}] {doc.get('title')}")
    print(f"    {doc.get('url')}")
```

### Example 2: Switch Vendors Easily

```python
query = "machine learning papers"

# Try Exa
exa_results = router.search("exa", SearchRequest(query=query, top_k=3))

# Try Valyu
valyu_results = router.search("valyu", SearchRequest(query=query, top_k=3))

# Same code structure, different results!
```

### Example 3: Access Raw Data

```python
result = router.search("valyu", SearchRequest(query="AI news", top_k=1))

# Full raw response from Valyu
import json
print(json.dumps(result.raw, indent=2))

# Raw data for first result
print(json.dumps(result.items[0].data, indent=2))
```

## Running the Demo

A simple demo script is included:

```bash
python demo.py
```

The demo shows a basic search example. Feel free to modify the vendor name to test different providers!

## Error Handling

The layer includes built-in error handling:

```python
from scrape_vendor_connector.errors import (
    VendorError,      # Base exception
    AuthError,        # 401/403 errors
    RateLimitError,   # 429 errors
    BadRequestError,  # 400-499 errors
    ServerError       # 500-599 errors
)

try:
    result = router.search("exa", SearchRequest(query="test"))
except AuthError:
    print("Invalid API key")
except RateLimitError:
    print("Rate limit exceeded")
except VendorError as e:
    print(f"Vendor error: {e}")
```

## Testing

Test scripts are provided for each vendor:

```bash
# Test Exa
python tests/test_exa.py

# Test Parallel AI
python tests/test_parallel.py

# Test Valyu
python tests/test_valyu.py
```

## Project Structure

```
scrape_vendor_connector/
├── __init__.py           # Package exports
├── config.py             # Configuration classes
├── router.py             # Main VendorRouter class
├── models.py             # Request/Response models
├── http_client.py        # HTTP client wrapper
├── errors.py             # Error classes
├── vendors/              # Vendor implementations
│   ├── base.py          # Base vendor client
│   ├── exa.py           # Exa implementation
│   ├── parallel.py      # Parallel AI implementation
│   └── valyu.py         # Valyu implementation
├── tests/               # Test scripts
├── demo.py              # Simple demo
├── requirements.txt     # Dependencies
└── README.md            # This file
```

## Benefits

✨ **Vendor Independence** - Switch vendors without changing code  
📊 **Raw Data Access** - Direct access to vendor-specific fields  
🎯 **Unified Interface** - Learn once, use everywhere  
🛡️ **Error Handling** - Built-in error management  
🔧 **Easy Configuration** - Simple API key management  
🚀 **Production Ready** - Type-safe with Pydantic validation  

## License

MIT

## Support

For issues or questions, please refer to the individual vendor documentation:
- [Exa API Docs](https://docs.exa.ai)
- [Parallel AI Docs](https://docs.parallel.ai)
- [Valyu Docs](https://docs.valyu.network)

