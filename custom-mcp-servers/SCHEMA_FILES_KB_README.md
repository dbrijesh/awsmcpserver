# Schema Files Knowledge Base MCP Server

A specialized MCP server for querying schema files, OpenAPI specifications, and data models from a Bedrock Knowledge Base.

## Features

This server provides specialized tools for working with API schemas and data models:

### Available Tools

1. **mcp_schema_files_kb_search_api_schemas**
   - Search for API schemas and OpenAPI specifications
   - Parameters: `api_name` (required), `schema_type` (openapi/json-schema/graphql/protobuf/all)
   - Example: Search for "user-service" OpenAPI specs

2. **mcp_schema_files_kb_find_data_models**
   - Find data models and entity definitions
   - Parameters: `entity_name` (required), `include_relationships` (boolean)
   - Example: Find "User" entity with relationships

3. **mcp_schema_files_kb_validate_schema_format**
   - Get schema validation and format requirements
   - Parameters: `schema_format` (openapi-3.0/openapi-3.1/json-schema-draft-7/etc.)
   - Example: Get OpenAPI 3.0 validation rules

4. **mcp_schema_files_kb_search_by_field**
   - Search schemas by specific field names or properties
   - Parameters: `field_name` (required), `field_type` (optional)
   - Example: Find all schemas with "user_id" field

5. **mcp_schema_files_kb_get_schema_examples**
   - Get example schemas and usage patterns
   - Parameters: `use_case` (required), `complexity` (simple/intermediate/complex)
   - Example: Get simple REST API examples

## Setup Instructions

### 1. Configure Knowledge Base ID

Edit `kb-schema-files-server/server.py` and replace:
```python
kb_id="SCHEMA_FILES_KB_ID"  # Replace with your actual KB ID
```

### 2. Update AWS Configuration

Modify the AWS region and profile in the server configuration:
```python
aws_region="us-east-1",     # Your AWS region
aws_profile="brijesh"       # Your AWS profile
```

### 3. Add to Kiro MCP Configuration

Add the following to your `~/.kiro/settings/mcp.json`:

```json
{
  "mcpServers": {
    "schema-files-kb": {
      "command": "python",
      "args": ["C:/Users/pc/Documents/awsmcp/mcp/samples/mcp-integration-with-kb/custom-mcp-servers/kb-schema-files-server/server.py"],
      "env": {
        "PYTHONPATH": "C:/Users/pc/Documents/awsmcp/mcp/samples/mcp-integration-with-kb/custom-mcp-servers",
        "AWS_PROFILE": "brijesh",
        "AWS_REGION": "us-east-1"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### 4. Test the Server

Test the server works correctly:
```bash
cd custom-mcp-servers
python kb-schema-files-server/server.py
```

The server should start without errors and wait for input (this is normal for MCP stdio mode).

## Usage Examples

Once configured in Kiro, you can use the tools like this:

### Search for API Schemas
```
Search for OpenAPI schemas for the user management API
```

### Find Data Models
```
Find the User entity data model with all relationships
```

### Get Schema Examples
```
Show me simple REST API schema examples
```

### Validate Schema Format
```
What are the validation requirements for OpenAPI 3.1?
```

## File Structure

```
kb-schema-files-server/
├── server.py                    # Main MCP server implementation
└── README.md                    # This documentation

shared/
├── base_kb_server.py           # Base server class
└── ...

schema-files-mcp-config.json    # MCP configuration template
test_schema_files.py            # Test script
```

## Troubleshooting

### Server Won't Start
1. Check that the knowledge base ID is correct
2. Verify AWS credentials are configured
3. Ensure Python dependencies are installed: `pip install -r requirements.txt`

### Tools Not Available
1. Check MCP server is connected in Kiro
2. Verify the server path in mcp.json is correct
3. Check server logs for errors

### Knowledge Base Access Issues
1. Verify AWS permissions for Bedrock
2. Check the knowledge base exists and is synced
3. Ensure the AWS profile has access to the KB

## Dependencies

- boto3
- mcp (Model Context Protocol library)
- asyncio
- Standard Python libraries

## License

This server is part of the MCP integration with Bedrock Knowledge Bases project.