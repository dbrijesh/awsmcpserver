"""
Base MCP server for Bedrock Knowledge Bases
"""
import asyncio
import json
import logging
from typing import Any, Dict, List, Optional

import boto3
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.server.lowlevel.server import NotificationOptions
from mcp.types import (
    Tool,
    TextContent,
)
from pydantic import BaseModel


class KnowledgeBaseConfig(BaseModel):
    """Configuration for a knowledge base"""
    kb_id: str
    name: str
    description: str
    aws_region: str = "us-east-1"
    aws_profile: Optional[str] = None


class BaseKnowledgeBaseServer:
    """Base class for Knowledge Base MCP servers"""
    
    def __init__(self, config: KnowledgeBaseConfig):
        self.config = config
        self.server = Server(config.name)
        self.bedrock_client = None
        self.logger = logging.getLogger(f"mcp.kb.{config.kb_id}")
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
    async def initialize_bedrock_client(self):
        """Initialize the Bedrock client"""
        try:
            session = boto3.Session(
                profile_name=self.config.aws_profile,
                region_name=self.config.aws_region
            )
            self.bedrock_client = session.client('bedrock-agent-runtime')
            self.logger.info(f"Initialized Bedrock client for KB {self.config.kb_id}")
        except Exception as e:
            self.logger.error(f"Failed to initialize Bedrock client: {e}")
            raise
    
    def register_tools(self):
        """Register MCP tools"""
        
        @self.server.list_tools()
        async def handle_list_tools() -> List[Tool]:
            """List available tools"""
            return [
                Tool(
                    name=f"query_{self.config.kb_id.lower()}",
                    description=f"Query the {self.config.name} knowledge base",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "The search query"
                            },
                            "max_results": {
                                "type": "integer",
                                "description": "Maximum number of results to return",
                                "default": 5,
                                "minimum": 1,
                                "maximum": 20
                            }
                        },
                        "required": ["query"]
                    }
                ),
                Tool(
                    name=f"get_{self.config.kb_id.lower()}_info",
                    description=f"Get information about the {self.config.name} knowledge base",
                    inputSchema={
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                )
            ]
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Handle tool calls"""
            try:
                if name == f"query_{self.config.kb_id.lower()}":
                    return await self._query_knowledge_base(arguments)
                elif name == f"get_{self.config.kb_id.lower()}_info":
                    return await self._get_kb_info()
                else:
                    raise ValueError(f"Unknown tool: {name}")
            except Exception as e:
                self.logger.error(f"Error in tool {name}: {e}")
                return [TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )]
        
        # Store the handler for access by subclasses
        self._base_call_tool_handler = handle_call_tool
    
    async def _query_knowledge_base(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Query the knowledge base"""
        query = arguments.get("query", "")
        max_results = arguments.get("max_results", 5)
        
        if not self.bedrock_client:
            await self.initialize_bedrock_client()
        
        try:
            response = self.bedrock_client.retrieve(
                knowledgeBaseId=self.config.kb_id,
                retrievalQuery={
                    'text': query
                },
                retrievalConfiguration={
                    'vectorSearchConfiguration': {
                        'numberOfResults': max_results
                    }
                }
            )
            
            results = []
            for result in response.get('retrievalResults', []):
                content = result.get('content', {}).get('text', '')
                location = result.get('location', {})
                score = result.get('score', 0)
                
                result_text = f"Content: {content}\n"
                result_text += f"Score: {score}\n"
                if location:
                    result_text += f"Source: {location}\n"
                result_text += "---\n"
                
                results.append(TextContent(
                    type="text",
                    text=result_text
                ))
            
            if not results:
                results.append(TextContent(
                    type="text",
                    text="No results found for the query."
                ))
            
            return results
            
        except Exception as e:
            self.logger.error(f"Error querying knowledge base: {e}")
            return [TextContent(
                type="text",
                text=f"Error querying knowledge base: {str(e)}"
            )]
    
    async def _get_kb_info(self) -> List[TextContent]:
        """Get knowledge base information"""
        info = {
            "knowledge_base_id": self.config.kb_id,
            "name": self.config.name,
            "description": self.config.description,
            "region": self.config.aws_region
        }
        
        return [TextContent(
            type="text",
            text=json.dumps(info, indent=2)
        )]
    
    async def run(self):
        """Run the MCP server"""
        self.register_tools()
        
        # Initialize Bedrock client
        await self.initialize_bedrock_client()
        
        self.logger.info(f"Starting MCP server for {self.config.name}")
        
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name=self.config.name,
                    server_version="1.0.0",
                    capabilities=self.server.get_capabilities(
                        notification_options=NotificationOptions(),
                        experimental_capabilities={}
                    ),
                ),
            )


def create_server(config: KnowledgeBaseConfig) -> BaseKnowledgeBaseServer:
    """Factory function to create a knowledge base server"""
    return BaseKnowledgeBaseServer(config)