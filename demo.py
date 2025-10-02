#!/usr/bin/env python3
"""
Simple Demo: Unified Scrape Vendor Connector

This demo shows how easy it is to search across multiple vendors
with a single, unified interface.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from scrape_vendor_connector.config import LayerConfig, VendorConfig
from scrape_vendor_connector.router import VendorRouter
from scrape_vendor_connector.models import SearchRequest


def main():
    print("\n" + "=" * 70)
    print("  🚀 Scrape Vendor Connector - Simple Demo")
    print("=" * 70 + "\n")
    
    # vendor config with api keys
    config = LayerConfig(
        exa=VendorConfig(api_key=os.getenv("EXA_API_KEY")),
        parallel=VendorConfig(api_key=os.getenv("PARALLEL_API_KEY")),
        valyu=VendorConfig(api_key=os.getenv("VALYU_API_KEY")),
    )
    
    router = VendorRouter(config)
    
    query = "best B2B sales tactics"
    
    print(f"Query: '{query}'\n")
    
    # change the vendor name to any configured vendors :D
    result = router.search("exa", SearchRequest(query=query, top_k=5))
    
    # print results (raw data from vendor)
    for i, doc in enumerate(result.items, 1):
        title = doc.get('title', 'No title')
        url = doc.get('url', 'No URL')
        score = doc.get('relevance_score') or doc.get('score')
        score_str = f"(score={score:.2f})" if score else ""
        
        print(f"[{i}] {title}")
        print(f"    {url} {score_str}")
    
    # Optional: Print raw response data
    # print("\n" + "=" * 70)
    # print("📦 Raw Response Data (uncomment to see)")
    # print("=" * 70)
    
    # Uncomment to see the full raw response from the vendor
    # import json
    # print("\nFull raw response:")
    # print(json.dumps(result.raw, indent=2))
    
    # Uncomment to see raw data for the first result
    # if result.items:
    #     print("\nRaw data for first result:")
    #     print(json.dumps(result.items[0].data, indent=2))


if __name__ == "__main__":
    main()
