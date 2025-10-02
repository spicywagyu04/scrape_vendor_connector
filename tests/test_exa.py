#!/usr/bin/env python3
"""
Test script for Exa API integration using the scrape vendor connector layer.

Usage:
    export EXA_API_KEY="your-api-key-here"
    python tests/test_exa.py

Or provide the API key directly in the script below.
"""

import sys
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file in the root directory
root_dir = Path(__file__).parent.parent
env_path = root_dir / '.env'
load_dotenv(dotenv_path=env_path)

# Add parent directory to path for imports
sys.path.insert(0, str(root_dir.parent))

# Import from the scrape_vendor_connector package
from scrape_vendor_connector.config import LayerConfig, VendorConfig
from scrape_vendor_connector.router import VendorRouter
from scrape_vendor_connector.models import SearchRequest


def test_simple_search():
    """Test basic search functionality with Exa"""
    
    # Get API key from environment or set it here
    api_key = os.getenv("EXA_API_KEY")
    
    if not api_key:
        print("⚠️  Please set your EXA_API_KEY environment variable")
        print("   export EXA_API_KEY='your-actual-key'")
        return
    
    # Configure the layer
    config = LayerConfig(
        exa=VendorConfig(
            api_key=api_key,
            timeout_s=30.0
        )
    )
    
    # Create router
    router = VendorRouter(config)
    
    # Simple search
    print("=" * 60)
    print("TEST 1: Simple Search")
    print("=" * 60)
    
    search_req = SearchRequest(
        query="Latest developments in LLM capabilities",
        top_k=5
    )
    
    try:
        result = router.search("exa", search_req)
        
        print("\n✅ Search successful!")
        print(f"   Vendor: {result.vendor}")
        print(f"   Results count: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
            if item.published_at:
                print(f"      Published: {item.published_at}")
            if item.snippet:
                print(f"      Snippet: {item.snippet[:100]}...")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_search_with_content():
    """Test search with content extraction (text=true)"""
    
    api_key = os.getenv("EXA_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        exa=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 2: Search with Content Extraction")
    print("=" * 60)
    
    # Search with content - pass text=True in extra params
    search_req = SearchRequest(
        query="Latest research in LLMs",
        top_k=3,
        extra={
            "text": True,  # Request full text content
            "type": "auto"  # Use auto search type
        }
    )
    
    try:
        result = router.search("exa", search_req)
        
        print("\n✅ Search with content successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
            if item.content:
                print(f"      Content length: {len(item.content)} chars")
                print(f"      Content preview: {item.content[:150]}...")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_advanced_search():
    """Test advanced search with filters and highlights"""
    
    api_key = os.getenv("EXA_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        exa=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 3: Advanced Search with Filters")
    print("=" * 60)
    
    # Advanced search with multiple parameters
    search_req = SearchRequest(
        query="Latest research in LLMs",
        top_k=5,
        extra={
            "type": "neural",
            "category": "research paper",
            "includeDomains": ["arxiv.org", "paperswithcode.com"],
            "text": True,
            "highlights": {
                "numSentences": 1,
                "highlightsPerUrl": 2,
                "query": "Key advancements"
            },
            "summary": {
                "query": "Main developments"
            }
        }
    )
    
    try:
        result = router.search("exa", search_req)
        
        print("\n✅ Advanced search successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
            print(f"      Source: {item.source}")
            if item.snippet:
                print(f"      Highlight: {item.snippet}")
            
            # Show raw data for debugging
            if item.raw.get("highlights"):
                print(f"      Raw highlights: {item.raw['highlights']}")
            if item.raw.get("summary"):
                print(f"      Summary: {item.raw['summary'][:200]}...")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_date_filtered_search():
    """Test search with date filters"""
    
    api_key = os.getenv("EXA_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        exa=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 4: Date Filtered Search")
    print("=" * 60)
    
    search_req = SearchRequest(
        query="AI breakthroughs",
        top_k=5,
        extra={
            "startPublishedDate": "2024-01-01T00:00:00.000Z",
            "endPublishedDate": "2024-12-31T00:00:00.000Z",
            "type": "auto"
        }
    )
    
    try:
        result = router.search("exa", search_req)
        
        print("\n✅ Date filtered search successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      Published: {item.published_at}")
            print(f"      URL: {item.url}")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def main():
    """Run all tests"""
    print("\n🧪 Testing Exa API Integration\n")
    
    # Run tests
    test_simple_search()
    test_search_with_content()
    test_advanced_search()
    test_date_filtered_search()
    
    print("\n" + "=" * 60)
    print("✨ All tests completed!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()

