#!/usr/bin/env python3
"""
Test script for Parallel AI API integration using the scrape vendor connector layer.

Usage:
    export PARALLEL_API_KEY="your-api-key-here"
    python tests/test_parallel.py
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
    """Test basic search functionality with Parallel AI"""
    
    # Get API key from environment
    api_key = os.getenv("PARALLEL_API_KEY")
    
    if not api_key:
        print("⚠️  Please set your PARALLEL_API_KEY environment variable")
        print("   export PARALLEL_API_KEY='your-actual-key'")
        print("   Or add it to your .env file:")
        print("   PARALLEL_API_KEY=your-actual-key")
        return
    
    # Configure the layer
    config = LayerConfig(
        parallel=VendorConfig(
            api_key=api_key,
            timeout_s=30.0
        )
    )
    
    # Create router
    router = VendorRouter(config)
    
    # Simple search
    print("=" * 60)
    print("TEST 1: Simple Search with Parallel AI")
    print("=" * 60)
    
    search_req = SearchRequest(
        query="Latest developments in AI and machine learning",
        top_k=5
    )
    
    try:
        result = router.search("parallel", search_req)
        
        print("\n✅ Search successful!")
        print(f"   Vendor: {result.vendor}")
        print(f"   Results count: {len(result.items)}")
        if result.raw.get("search_id"):
            print(f"   Search ID: {result.raw['search_id']}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
            if item.snippet:
                print(f"      Excerpts: {item.snippet[:200]}...")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_search_with_processor():
    """Test search with different processors (base vs pro)"""
    
    api_key = os.getenv("PARALLEL_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        parallel=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 2: Search with Pro Processor")
    print("=" * 60)
    
    # Search with pro processor
    search_req = SearchRequest(
        query="Recent breakthroughs in quantum computing",
        top_k=3,
        extra={
            "processor": "pro"  # Use the pro processor
        }
    )
    
    try:
        result = router.search("parallel", search_req)
        
        print("\n✅ Search with pro processor successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
            if item.snippet:
                print(f"      Excerpts: {item.snippet[:150]}...")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_search_with_keyword_queries():
    """Test search using search_queries instead of objective"""
    
    api_key = os.getenv("PARALLEL_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        parallel=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 3: Search with Keyword Queries")
    print("=" * 60)
    
    # Use search_queries instead of objective for more traditional search
    search_req = SearchRequest(
        query="artificial intelligence",  # This will be used as objective
        top_k=5,
        extra={
            "search_queries": [
                "artificial intelligence research papers",
                "AI breakthroughs 2024"
            ],
            "objective": None  # Override to use search_queries only
        }
    )
    
    try:
        result = router.search("parallel", search_req)
        
        print("\n✅ Keyword search successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_search_with_source_policy():
    """Test search with source policy (preferred/disallowed domains)"""
    
    api_key = os.getenv("PARALLEL_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        parallel=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 4: Search with Source Policy")
    print("=" * 60)
    
    search_req = SearchRequest(
        query="Python programming tutorials and best practices",
        top_k=5,
        extra={
            "source_policy": {
                "allowed_domains": ["github.com", "stackoverflow.com", "python.org"],
                # "disallowed_domains": ["example.com"]  # Optional
            }
        }
    )
    
    try:
        result = router.search("parallel", search_req)
        
        print("\n✅ Search with source policy successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def main():
    """Run all tests"""
    print("\n🧪 Testing Parallel AI Integration\n")
    
    # Run tests
    test_simple_search()
    test_search_with_processor()
    test_search_with_keyword_queries()
    test_search_with_source_policy()
    
    print("\n" + "=" * 60)
    print("✨ All tests completed!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()

