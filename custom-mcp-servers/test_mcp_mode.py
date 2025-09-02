#!/usr/bin/env python3
"""
Test the MCP server in stdio mode (simulated)
"""
import asyncio
import json
import sys
from pathlib import Path

# Add paths
sys.path.append(str(Path(__file__).parent / "shared"))
sys.path.append(str(Path(__file__).parent / "api-guidelines-kb-server"))

from server import APIGuidelinesKBServer


async def test_mcp_tools():
    """Test the MCP server tools without stdio"""
    
    print("Testing MCP Server Tools...")
    
    # Create server
    server = APIGuidelinesKBServer()
    
    try:
        # Initialize
        await server.initialize_bedrock_client()
        server.register_tools()
        
        print("✅ Server initialized and tools registered")
        
        # Get list of tools
        tools_handler = None
        for handler_name, handler in server.server._tool_handlers.items():
            if handler_name == 'list_tools':
                tools_handler = handler
                break
        
        if tools_handler:
            tools = await tools_handler()
            print(f"✅ Found {len(tools)} tools:")
            for tool in tools:
                print(f"  - {tool.name}: {tool.description}")
        
        # Test a tool call
        call_handler = None
        for handler_name, handler in server.server._tool_handlers.items():
            if handler_name == 'call_tool':
                call_handler = handler
                break
        
        if call_handler:
            print("\n🔍 Testing tool call: get_security_principles")
            result = await call_handler("get_security_principles", {})
            print(f"✅ Tool call successful, got {len(result)} results")
            if result:
                print(f"First result preview: {result[0].text[:200]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = asyncio.run(test_mcp_tools())
    if success:
        print("\n🎉 MCP server tools test passed!")
    else:
        print("\n💥 MCP server tools test failed!")
        sys.exit(1)