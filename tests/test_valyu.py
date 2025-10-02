#!/usr/bin/env python3
"""
Test script for Valyu API integration using the scrape vendor connector layer.

Usage:
    export VALYU_API_KEY="your-api-key-here"
    python tests/test_valyu.py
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
    """Test basic search functionality with Valyu"""
    
    # Get API key from environment
    api_key = os.getenv("VALYU_API_KEY")
    
    if not api_key:
        print("⚠️  Please set your VALYU_API_KEY environment variable")
        print("   export VALYU_API_KEY='your-actual-key'")
        print("   Or add it to your .env file:")
        print("   VALYU_API_KEY=your-actual-key")
        return
    
    # Configure the layer
    config = LayerConfig(
        valyu=VendorConfig(
            api_key=api_key,
            timeout_s=30.0
        )
    )
    
    # Create router
    router = VendorRouter(config)
    
    # Simple search
    print("=" * 60)
    print("TEST 1: Simple DeepSearch (All Sources)")
    print("=" * 60)
    
    search_req = SearchRequest(
        query="latest developments in quantum computing",
        top_k=5
    )
    
    try:
        result = router.search("valyu", search_req)
        
        print("\n✅ Search successful!")
        print(f"   Vendor: {result.vendor}")
        print(f"   Results count: {len(result.items)}")
        if result.raw.get("tx_id"):
            print(f"   Transaction ID: {result.raw['tx_id']}")
        if result.raw.get("total_cost_dollars"):
            print(f"   Total cost: ${result.raw['total_cost_dollars']:.6f}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      URL: {item.url}")
            if item.snippet:
                print(f"      Description: {item.snippet[:150]}...")
            if item.score:
                print(f"      Relevance: {item.score:.2f}")
            if item.raw.get("source_type"):
                print(f"      Source Type: {item.raw['source_type']}")
            if item.published_at:
                print(f"      Published: {item.published_at}")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_fast_mode():
    """Test search with fast mode enabled"""
    
    api_key = os.getenv("VALYU_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        valyu=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 2: Fast Mode Search")
    print("=" * 60)
    
    # Search with fast mode for reduced latency
    search_req = SearchRequest(
        query="latest market trends in tech stocks",
        top_k=5,
        extra={
            "fast_mode": True  # Enable fast mode for quicker results
        }
    )
    
    try:
        result = router.search("valyu", search_req)
        
        print("\n✅ Fast mode search successful!")
        print(f"   Results: {len(result.items)}")
        if result.raw.get("fast_mode"):
            print(f"   Fast mode: Enabled")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      Source: {item.raw.get('source_type', 'N/A')}")
            if item.snippet:
                print(f"      Description: {item.snippet[:100]}...")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_search_types():
    """Test different search types (web, proprietary, all)"""
    
    api_key = os.getenv("VALYU_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        valyu=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 3: Search Types - Web Only")
    print("=" * 60)
    
    # Search web sources only
    search_req = SearchRequest(
        query="current events in artificial intelligence",
        top_k=3,
        extra={
            "search_type": "web"  # Only search web sources
        }
    )
    
    try:
        result = router.search("valyu", search_req)
        
        print("\n✅ Web-only search successful!")
        print(f"   Results: {len(result.items)}")
        
        if result.raw.get("results_by_source"):
            print(f"   Sources breakdown: {result.raw['results_by_source']}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      Type: {item.raw.get('source_type', 'N/A')}")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_ai_agent_mode():
    """Test search optimized for AI agent tool calls"""
    
    api_key = os.getenv("VALYU_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        valyu=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 4: AI Agent Optimized Search")
    print("=" * 60)
    
    # Search optimized for AI processing
    search_req = SearchRequest(
        query="latest AI research papers on transformers",
        top_k=5,
        extra={
            "is_tool_call": True,  # Optimize for AI agent usage
            "search_type": "proprietary"  # Research papers only
        }
    )
    
    try:
        result = router.search("valyu", search_req)
        
        print("\n✅ AI agent search successful!")
        print(f"   Results: {len(result.items)}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      Source: {item.raw.get('source', 'N/A')}")
            print(f"      Type: {item.raw.get('source_type', 'N/A')}")
            if item.score:
                print(f"      Relevance: {item.score:.2f}")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_response_length_control():
    """Test different response length options"""
    
    api_key = os.getenv("VALYU_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        valyu=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 5: Response Length Control")
    print("=" * 60)
    
    # Get short snippets for quick overview
    search_req = SearchRequest(
        query="renewable energy trends",
        top_k=3,
        extra={
            "response_length": "short"  # ~25k characters per result
        }
    )
    
    try:
        result = router.search("valyu", search_req)
        
        print("\n✅ Short response search successful!")
        print(f"   Results: {len(result.items)}")
        if result.raw.get("total_characters"):
            print(f"   Total characters: {result.raw['total_characters']:,}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            if item.content:
                print(f"      Content length: {len(item.content):,} chars")
                print(f"      Preview: {item.content[:150]}...")
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def test_financial_data():
    """Test search for financial and market data"""
    
    api_key = os.getenv("VALYU_API_KEY")
    
    if not api_key:
        print("\n⚠️  Skipping test - API key not set")
        return
    
    config = LayerConfig(
        valyu=VendorConfig(api_key=api_key)
    )
    
    router = VendorRouter(config)
    
    print("\n" + "=" * 60)
    print("TEST 6: Financial Data Search")
    print("=" * 60)
    
    search_req = SearchRequest(
        query="NVIDIA stock market analysis and earnings reports",
        top_k=5,
        extra={
            "search_type": "all"  # Include financial data sources
        }
    )
    
    try:
        result = router.search("valyu", search_req)
        
        print("\n✅ Financial search successful!")
        print(f"   Results: {len(result.items)}")
        
        # Group by source type
        source_types = {}
        for item in result.items:
            src_type = item.raw.get('source_type', 'unknown')
            source_types[src_type] = source_types.get(src_type, 0) + 1
        
        print(f"   Source types found: {source_types}")
        
        for i, item in enumerate(result.items, 1):
            print(f"\n   Result {i}:")
            print(f"      Title: {item.title}")
            print(f"      Type: {item.raw.get('source_type', 'N/A')}")
            print(f"      Data Type: {item.raw.get('data_type', 'N/A')}")
            if item.raw.get('price'):
                print(f"      Cost: ${item.raw['price']:.6f}")
                
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


def main():
    """Run all tests"""
    print("\n🧪 Testing Valyu DeepSearch Integration\n")
    
    # Run tests
    test_simple_search()
    test_fast_mode()
    test_search_types()
    test_ai_agent_mode()
    test_response_length_control()
    test_financial_data()
    
    print("\n" + "=" * 60)
    print("✨ All tests completed!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()

