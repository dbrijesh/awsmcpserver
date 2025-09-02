#!/usr/bin/env python3
"""
MCP Server for API Guidelines Knowledge Base
Knowledge Base ID: 2RJXMA9FST
"""
import asyncio
import sys
import os
from typing import List, Dict, Any

# Add the shared directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from base_kb_server import BaseKnowledgeBaseServer, KnowledgeBaseConfig
from mcp.types import Tool, TextContent


class APIGuidelinesKBServer(BaseKnowledgeBaseServer):
    """Specialized MCP server for API Guidelines Knowledge Base"""
    
    def __init__(self):
        config = KnowledgeBaseConfig(
            kb_id="2RJXMA9FST",
            name="API Guidelines Knowledge Base",
            description="Enterprise API design guidelines, security principles, and best practices",
            aws_region="us-east-1",
            aws_profile="brijesh"
        )
        super().__init__(config)
    
    def register_tools(self):
        """Register specialized tools for API Guidelines"""
        # Call parent to register base tools
        super().register_tools()
        
        # Add specialized tools
        
        # First register base tools
        super().register_tools()
        
        @self.server.list_tools()
        async def handle_list_tools() -> List[Tool]:
            """List available tools with API Guidelines specific tools"""
            base_tools = [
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
            
            specialized_tools = [
                Tool(
                    name="get_security_principles",
                    description="Get security and authentication principles from API guidelines",
                    inputSchema={
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                ),
                Tool(
                    name="get_design_patterns",
                    description="Get API design patterns and best practices",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "pattern_type": {
                                "type": "string",
                                "description": "Type of pattern (e.g., 'authentication', 'error-handling', 'logging')",
                                "enum": ["authentication", "error-handling", "logging", "resiliency", "testing", "all"]
                            }
                        },
                        "required": []
                    }
                ),
                Tool(
                    name="search_guidelines",
                    description="Search API guidelines with predefined categories",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "category": {
                                "type": "string",
                                "description": "Guideline category",
                                "enum": ["security", "authentication", "authorization", "logging", "testing", "deployment", "database", "api-design"]
                            },
                            "detailed": {
                                "type": "boolean",
                                "description": "Return detailed results",
                                "default": False
                            }
                        },
                        "required": ["category"]
                    }
                )
            ]
            
            return base_tools + specialized_tools
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Handle specialized tool calls"""
            try:
                if name == "get_security_principles":
                    return await self._get_security_principles()
                elif name == "get_design_patterns":
                    return await self._get_design_patterns(arguments)
                elif name == "search_guidelines":
                    return await self._search_guidelines(arguments)
                else:
                    # Delegate to parent for base tools
                    return await self._base_call_tool_handler(name, arguments)
            except Exception as e:
                self.logger.error(f"Error in specialized tool {name}: {e}")
                return [TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )]
    
    async def _get_security_principles(self) -> List[TextContent]:
        """Get security principles from the knowledge base"""
        query_args = {
            "query": "security authentication authorization JWT Cognito claims validation",
            "max_results": 8
        }
        return await self._query_knowledge_base(query_args)
    
    async def _get_design_patterns(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Get design patterns based on type"""
        pattern_type = arguments.get("pattern_type", "all")
        
        query_map = {
            "authentication": "JWT authentication Cognito token validation",
            "error-handling": "error handling exception middleware HTTP status codes",
            "logging": "structured logging correlation ID tracing OpenTelemetry",
            "resiliency": "retry circuit breaker Polly HttpClient timeout",
            "testing": "unit tests integration tests contract tests",
            "all": "design principles patterns best practices"
        }
        
        query = query_map.get(pattern_type, query_map["all"])
        query_args = {
            "query": query,
            "max_results": 10
        }
        return await self._query_knowledge_base(query_args)
    
    async def _search_guidelines(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Search guidelines by category"""
        category = arguments.get("category")
        detailed = arguments.get("detailed", False)
        
        category_queries = {
            "security": "security JWT authentication authorization Cognito",
            "authentication": "authentication JWT token validation Cognito",
            "authorization": "authorization claims validation policy-based",
            "logging": "logging structured JSON correlation tracing",
            "testing": "testing unit integration contract performance",
            "deployment": "deployment CI/CD Docker containerization IaC",
            "database": "database Aurora EF Core migrations connection pooling",
            "api-design": "API design versioning OpenAPI REST pagination"
        }
        
        query = category_queries.get(category, category)
        max_results = 15 if detailed else 8
        
        query_args = {
            "query": query,
            "max_results": max_results
        }
        return await self._query_knowledge_base(query_args)


async def main():
    """Main entry point"""
    server = APIGuidelinesKBServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())