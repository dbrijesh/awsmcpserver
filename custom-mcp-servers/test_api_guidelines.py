#!/usr/bin/env python3
"""
Test script specifically for API Guidelines MCP server
"""
import asyncio
import sys
from pathlib import Path

# Add paths
sys.path.append(str(Path(__file__).parent / "shared"))
sys.path.append(str(Path(__file__).parent / "api-guidelines-kb-server"))

from server import APIGuidelinesKBServer


async def test_api_guidelines_server():
    """Test the API Guidelines MCP server functionality"""
    
    print("Testing API Guidelines MCP Server...")
    
    # Create server
    server = APIGuidelinesKBServer()
    
    try:
        # Initialize Bedrock client
        await server.initialize_bedrock_client()
        print("✅ Bedrock client initialized successfully")
        
        # Test base query
        print("\n🔍 Testing base query...")
        test_query = {
            "query": "authentication JWT",
            "max_results": 2
        }
        
        results = await server._query_knowledge_base(test_query)
        print(f"✅ Base query test successful, got {len(results)} results")
        
        # Test security principles
        print("\n🔒 Testing security principles...")
        security_results = await server._get_security_principles()
        print(f"✅ Security principles test successful, got {len(security_results)} results")
        
        # Show first result
        if security_results:
            print(f"First security result preview:")
            print(security_results[0].text[:300] + "...")
        
        # Test design patterns
        print("\n🏗️ Testing design patterns...")
        pattern_args = {"pattern_type": "authentication"}
        pattern_results = await server._get_design_patterns(pattern_args)
        print(f"✅ Design patterns test successful, got {len(pattern_results)} results")
        
        # Test guidelines search
        print("\n📋 Testing guidelines search...")
        search_args = {"category": "security", "detailed": False}
        search_results = await server._search_guidelines(search_args)
        print(f"✅ Guidelines search test successful, got {len(search_results)} results")
        
        # Test KB info
        print("\n📊 Testing KB info...")
        info_results = await server._get_kb_info()
        print(f"✅ KB info test successful:")
        print(info_results[0].text)
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = asyncio.run(test_api_guidelines_server())
    if success:
        print("\n🎉 All API Guidelines server tests passed!")
    else:
        print("\n💥 API Guidelines server tests failed!")
        sys.exit(1)