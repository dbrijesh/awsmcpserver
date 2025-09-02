# Custom MCP Servers Usage Guide

## Quick Start

### 1. Install Dependencies
```bash
cd custom-mcp-servers
pip install -r requirements.txt
```

### 2. Test the API Guidelines Server
```bash
python test_server.py
```

### 3. Run the API Guidelines Server
```bash
cd api-guidelines-kb-server
python server.py
```

## Creating New Knowledge Base Servers

### Method 1: Using the Setup Script
```bash
# Create a new server for your knowledge base
python setup.py create KB_ID "Knowledge Base Name" "Description" us-east-1 brijesh

# Example:
python setup.py create ABCD1234 "Security Policies KB" "Security policies and procedures" us-east-1 brijesh
```

### Method 2: Manual Creation
1. Copy the `template-kb-server` directory
2. Rename it to `your-kb-name-server`
3. Edit `server.py` and replace:
   - `YOUR_KB_ID_HERE` with your actual KB ID
   - `Your Knowledge Base Name` with descriptive name
   - `Description of your knowledge base content` with description
   - AWS region and profile as needed

## Available Tools

Each server provides these base tools:

### Base Tools (All Servers)
- `query_{kb_id}` - Query the knowledge base with natural language
- `get_{kb_id}_info` - Get knowledge base metadata

### API Guidelines Server Specialized Tools
- `get_security_principles` - Get security and authentication principles
- `get_design_patterns` - Get API design patterns by category
- `search_guidelines` - Search by predefined categories (security, authentication, etc.)

## Configuration for Kiro

### Generate MCP Configuration
```bash
python setup.py config
```

This creates `mcp-config.json` with the configuration for all your servers.

### Manual Configuration
Add to your Kiro MCP settings (`~/.kiro/settings/mcp.json`):

```json
{
  "mcpServers": {
    "api-guidelines": {
      "command": "python",
      "args": ["/path/to/custom-mcp-servers/api-guidelines-kb-server/server.py"],
      "env": {
        "AWS_PROFILE": "brijesh",
        "AWS_REGION": "us-east-1"
      },
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

## Testing Your Servers

### Test Individual Server
```bash
# Test the base functionality
python test_server.py

# Test specific server
cd your-kb-server
python server.py
```

### Test in Kiro
1. Add server to MCP configuration
2. Restart Kiro or reconnect MCP servers
3. Try queries like:
   - "What are the security principles?" (uses API Guidelines server)
   - "Search for authentication patterns"

## Customization Examples

### Adding Specialized Tools
Edit your server's `register_tools()` method to add custom tools:

```python
Tool(
    name="search_compliance_rules",
    description="Search for compliance and regulatory rules",
    inputSchema={
        "type": "object",
        "properties": {
            "regulation": {
                "type": "string",
                "enum": ["GDPR", "SOX", "PCI-DSS", "HIPAA"]
            }
        },
        "required": ["regulation"]
    }
)
```

### Custom Query Processing
Override `_query_knowledge_base()` to add preprocessing:

```python
async def _query_knowledge_base(self, arguments: Dict[str, Any]) -> List[TextContent]:
    query = arguments.get("query", "")
    
    # Add domain-specific context
    enhanced_query = f"In the context of {self.config.name}: {query}"
    
    # Call parent method with enhanced query
    arguments["query"] = enhanced_query
    return await super()._query_knowledge_base(arguments)
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure you're running from the correct directory and PYTHONPATH is set
2. **AWS Credentials**: Ensure your AWS profile is configured correctly
3. **Knowledge Base Access**: Verify the KB ID and that your AWS account has access

### Debug Mode
Set environment variable for detailed logging:
```bash
export PYTHONPATH=/path/to/custom-mcp-servers
export MCP_LOG_LEVEL=DEBUG
python your-server/server.py
```

### Logs
Check server logs for detailed error information. Each server logs to its own logger namespace.

## Best Practices

1. **One Server Per Knowledge Base**: Keep servers focused on single knowledge bases
2. **Descriptive Tool Names**: Use clear, descriptive names for your tools
3. **Error Handling**: Always handle errors gracefully and return meaningful messages
4. **Documentation**: Document your specialized tools and their purposes
5. **Testing**: Test your servers before deploying to Kiro