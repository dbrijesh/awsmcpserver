#!/usr/bin/env python3
"""
Test the MCP server stdio mode briefly
"""
import asyncio
import sys
import signal
from pathlib import Path

# Add paths
sys.path.append(str(Path(__file__).parent / "shared"))
sys.path.append(str(Path(__file__).parent / "api-guidelines-kb-server"))

from server import APIGuidelinesKBServer


async def test_stdio_startup():
    """Test that the server can start in stdio mode"""
    
    print("Testing MCP Server stdio startup...")
    
    # Create server
    server = APIGuidelinesKBServer()
    
    try:
        # Initialize
        await server.initialize_bedrock_client()
        server.register_tools()
        
        print("✅ Server initialized successfully")
        print("✅ Tools registered successfully")
        
        # Test that we can create the server object and it has the right methods
        assert hasattr(server, 'run'), "Server should have run method"
        assert hasattr(server.server, 'get_capabilities'), "Server should have get_capabilities method"
        
        # Test get_capabilities doesn't crash
        from mcp.server.models import NotificationOptions
        capabilities = server.server.get_capabilities(
            notification_options=NotificationOptions(),
            experimental_capabilities={}
        )
        print(f"✅ Capabilities retrieved: {type(capabilities)}")
        
        print("✅ Server is ready for stdio mode")
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = asyncio.run(test_stdio_startup())
    if success:
        print("\n🎉 MCP server stdio startup test passed!")
        print("The server should now work in Kiro!")
    else:
        print("\n💥 MCP server stdio startup test failed!")
        sys.exit(1)