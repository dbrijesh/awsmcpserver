#!/usr/bin/env python3
"""
Template MCP Server for Knowledge Base
Replace the configuration below with your specific knowledge base details
"""
import asyncio
import sys
import os

# Add the shared directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from base_kb_server import BaseKnowledgeBaseServer, KnowledgeBaseConfig


class TemplateKBServer(BaseKnowledgeBaseServer):
    """Template MCP server for a knowledge base - customize as needed"""
    
    def __init__(self):
        # TODO: Replace with your knowledge base configuration
        config = KnowledgeBaseConfig(
            kb_id="YOUR_KB_ID_HERE",  # Replace with actual KB ID
            name="Your Knowledge Base Name",  # Replace with descriptive name
            description="Description of your knowledge base content",  # Replace with description
            aws_region="us-east-1",  # Replace with your region
            aws_profile="brijesh"  # Replace with your AWS profile
        )
        super().__init__(config)
    
    def register_tools(self):
        """Register specialized tools for this knowledge base"""
        # Call parent to register base tools
        super().register_tools()
        
        # Add your specialized tools here
        from mcp.types import Tool, TextContent
        from typing import List, Dict, Any
        
        @self.server.list_tools()
        async def handle_list_tools() -> List[Tool]:
            """List available tools with specialized tools"""
            base_tools = await super(TemplateKBServer, self).server._tool_handlers['list_tools']()
            
            # TODO: Add your specialized tools here
            specialized_tools = [
                Tool(
                    name="search_specific_topic",
                    description="Search for specific topics in this knowledge base",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "topic": {
                                "type": "string",
                                "description": "The topic to search for"
                            }
                        },
                        "required": ["topic"]
                    }
                )
            ]
            
            return base_tools + specialized_tools
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Handle specialized tool calls"""
            try:
                if name == "search_specific_topic":
                    return await self._search_specific_topic(arguments)
                else:
                    # Delegate to parent for base tools
                    return await super()._handle_tool_call(name, arguments)
            except Exception as e:
                self.logger.error(f"Error in specialized tool {name}: {e}")
                return [TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )]
    
    async def _search_specific_topic(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Search for a specific topic"""
        topic = arguments.get("topic", "")
        
        query_args = {
            "query": topic,
            "max_results": 10
        }
        return await self._query_knowledge_base(query_args)


async def main():
    """Main entry point"""
    server = TemplateKBServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())