#!/usr/bin/env python3
"""
MCP Server for Schema Files Knowledge Base
Specialized server for API schemas, OpenAPI specs, and data models
"""
import asyncio
import sys
import os
from typing import Dict, List, Any

# Add the shared directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'shared'))

from base_kb_server import BaseKnowledgeBaseServer, KnowledgeBaseConfig
from mcp.types import TextContent, Tool


class SchemaFilesKBServer(BaseKnowledgeBaseServer):
    """MCP server for Schema Files Knowledge Base"""
    
    def __init__(self):
        # Configure for Schema Files Knowledge Base
        config = KnowledgeBaseConfig(
            kb_id="2RJXMA9FST",  # Replace with actual KB ID
            name="Schema Files Knowledge Base",
            description="Knowledge base containing API schemas, OpenAPI specs, and data models",
            aws_region="us-east-1",
            aws_profile="brijesh"
        )
        super().__init__(config)
    
    def register_tools(self):
        """Register specialized tools for schema files"""
        # Register base tools first
        super().register_tools()
        
        @self.server.list_tools()
        async def handle_list_tools() -> List[Tool]:
            """List available tools including schema-specific tools"""
            # Get base tools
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
            
            schema_tools = [
                Tool(
                    name="mcp_schema_files_kb_search_api_schemas",
                    description="Search for API schemas and OpenAPI specifications",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "api_name": {
                                "type": "string",
                                "description": "Name of the API or service to search schemas for"
                            },
                            "schema_type": {
                                "type": "string",
                                "enum": ["openapi", "json-schema", "graphql", "protobuf", "all"],
                                "description": "Type of schema to search for",
                                "default": "all"
                            }
                        },
                        "required": ["api_name"]
                    }
                ),
                Tool(
                    name="mcp_schema_files_kb_find_data_models",
                    description="Find data models and entity definitions",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "entity_name": {
                                "type": "string",
                                "description": "Name of the entity or data model to find"
                            },
                            "include_relationships": {
                                "type": "boolean",
                                "description": "Include related entities and relationships",
                                "default": True
                            }
                        },
                        "required": ["entity_name"]
                    }
                ),
                Tool(
                    name="mcp_schema_files_kb_validate_schema_format",
                    description="Get information about schema validation and format requirements",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "schema_format": {
                                "type": "string",
                                "enum": ["openapi-3.0", "openapi-3.1", "json-schema-draft-7", "json-schema-2019-09", "graphql"],
                                "description": "Schema format to get validation info for"
                            }
                        },
                        "required": ["schema_format"]
                    }
                ),
                Tool(
                    name="mcp_schema_files_kb_search_by_field",
                    description="Search schemas by specific field names or properties",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "field_name": {
                                "type": "string",
                                "description": "Name of the field or property to search for"
                            },
                            "field_type": {
                                "type": "string",
                                "description": "Expected type of the field (optional)"
                            }
                        },
                        "required": ["field_name"]
                    }
                ),
                Tool(
                    name="mcp_schema_files_kb_get_schema_examples",
                    description="Get example schemas and usage patterns",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "use_case": {
                                "type": "string",
                                "description": "Specific use case or pattern to get examples for"
                            },
                            "complexity": {
                                "type": "string",
                                "enum": ["simple", "intermediate", "complex"],
                                "description": "Complexity level of examples",
                                "default": "intermediate"
                            }
                        },
                        "required": ["use_case"]
                    }
                )
            ]
            
            return base_tools + schema_tools
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Handle schema-specific tool calls"""
            try:
                if name == "mcp_schema_files_kb_search_api_schemas":
                    return await self._search_api_schemas(arguments)
                elif name == "mcp_schema_files_kb_find_data_models":
                    return await self._find_data_models(arguments)
                elif name == "mcp_schema_files_kb_validate_schema_format":
                    return await self._validate_schema_format(arguments)
                elif name == "mcp_schema_files_kb_search_by_field":
                    return await self._search_by_field(arguments)
                elif name == "mcp_schema_files_kb_get_schema_examples":
                    return await self._get_schema_examples(arguments)
                elif name == f"query_{self.config.kb_id.lower()}":
                    return await self._query_knowledge_base(arguments)
                elif name == f"get_{self.config.kb_id.lower()}_info":
                    return await self._get_kb_info()
                else:
                    raise ValueError(f"Unknown tool: {name}")
            except Exception as e:
                self.logger.error(f"Error in schema tool {name}: {e}")
                return [TextContent(
                    type="text",
                    text=f"Error: {str(e)}"
                )]
    
    async def _search_api_schemas(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Search for API schemas and OpenAPI specifications"""
        api_name = arguments.get("api_name", "")
        schema_type = arguments.get("schema_type", "all")
        
        if schema_type == "all":
            query = f"API schema OpenAPI specification for {api_name}"
        else:
            query = f"{schema_type} schema specification for {api_name} API"
        
        query_args = {
            "query": query,
            "max_results": 8
        }
        return await self._query_knowledge_base(query_args)
    
    async def _find_data_models(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Find data models and entity definitions"""
        entity_name = arguments.get("entity_name", "")
        include_relationships = arguments.get("include_relationships", True)
        
        if include_relationships:
            query = f"data model entity definition {entity_name} relationships properties fields"
        else:
            query = f"data model entity definition {entity_name} properties fields"
        
        query_args = {
            "query": query,
            "max_results": 6
        }
        return await self._query_knowledge_base(query_args)
    
    async def _validate_schema_format(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Get schema validation and format requirements"""
        schema_format = arguments.get("schema_format", "")
        
        query = f"schema validation format requirements {schema_format} specification rules"
        
        query_args = {
            "query": query,
            "max_results": 5
        }
        return await self._query_knowledge_base(query_args)
    
    async def _search_by_field(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Search schemas by field names or properties"""
        field_name = arguments.get("field_name", "")
        field_type = arguments.get("field_type", "")
        
        if field_type:
            query = f"schema field property {field_name} type {field_type} definition"
        else:
            query = f"schema field property {field_name} definition usage"
        
        query_args = {
            "query": query,
            "max_results": 6
        }
        return await self._query_knowledge_base(query_args)
    
    async def _get_schema_examples(self, arguments: Dict[str, Any]) -> List[TextContent]:
        """Get example schemas and usage patterns"""
        use_case = arguments.get("use_case", "")
        complexity = arguments.get("complexity", "intermediate")
        
        query = f"schema example {use_case} {complexity} pattern template sample"
        
        query_args = {
            "query": query,
            "max_results": 5
        }
        return await self._query_knowledge_base(query_args)
    
    async def _get_kb_info(self) -> List[TextContent]:
        """Get knowledge base information"""
        import json
        info = {
            "knowledge_base_id": self.config.kb_id,
            "name": self.config.name,
            "description": self.config.description,
            "region": self.config.aws_region,
            "specialized_tools": [
                "search_api_schemas",
                "find_data_models", 
                "validate_schema_format",
                "search_by_field",
                "get_schema_examples"
            ]
        }
        
        return [TextContent(
            type="text",
            text=json.dumps(info, indent=2)
        )]


async def main():
    """Main entry point"""
    server = SchemaFilesKBServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())