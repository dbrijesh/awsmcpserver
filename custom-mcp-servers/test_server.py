#!/usr/bin/env python3
"""
Test script for MCP servers
"""
import asyncio
import json
import sys
from pathlib import Path

# Add shared to path
sys.path.append(str(Path(__file__).parent / "shared"))

from base_kb_server import KnowledgeBaseConfig, BaseKnowledgeBaseServer


async def test_server():
    """Test the MCP server functionality"""
    
    # Test configuration
    config = KnowledgeBaseConfig(
        kb_id="2RJXMA9FST",
        name="Test API Guidelines KB",
        description="Test server for API Guidelines",
        aws_region="us-east-1",
        aws_profile="brijesh"
    )
    
    # Create server
    server = BaseKnowledgeBaseServer(config)
    
    try:
        # Initialize Bedrock client
        await server.initialize_bedrock_client()
        print("✅ Bedrock client initialized successfully")
        
        # Test query
        test_query = {
            "query": "authentication principles",
            "max_results": 3
        }
        
        results = await server._query_knowledge_base(test_query)
        print(f"✅ Query test successful, got {len(results)} results")
        
        for i, result in enumerate(results[:2]):  # Show first 2 results
            print(f"\nResult {i+1}:")
            print(result.text[:200] + "..." if len(result.text) > 200 else result.text)
        
        # Test KB info
        info_results = await server._get_kb_info()
        print(f"\n✅ KB info test successful:")
        print(info_results[0].text)
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False
    
    return True


if __name__ == "__main__":
    print("Testing MCP server functionality...")
    success = asyncio.run(test_server())
    if success:
        print("\n🎉 All tests passed!")
    else:
        print("\n💥 Tests failed!")
        sys.exit(1)