# Manual MCP Configuration Merge Instructions

Since I can't directly access your Kiro MCP configuration file, here are the manual steps to add the Schema Files KB server:

## Step 1: Locate Your MCP Configuration

Open this file in a text editor:
```
C:\Users\pc\.kiro\settings\mcp.json
```

## Step 2: Add the Schema Files Server

Add the following server configuration to your existing `mcpServers` section:

```json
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
```

## Step 3: Complete Configuration Example

Your final mcp.json should look something like this:

```json
{
  "mcpServers": {
    "api-guidelines-kb": {
      "command": "python",
      "args": ["C:/Users/pc/Documents/awsmcp/mcp/samples/mcp-integration-with-kb/custom-mcp-servers/api-guidelines-kb-server/server.py"],
      "env": {
        "PYTHONPATH": "C:/Users/pc/Documents/awsmcp/mcp/samples/mcp-integration-with-kb/custom-mcp-servers",
        "AWS_PROFILE": "brijesh",
        "AWS_REGION": "us-east-1"
      },
      "disabled": false,
      "autoApprove": []
    },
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

## Step 4: Update Knowledge Base ID

Before testing, update the KB ID in the server file:

1. Open: `custom-mcp-servers/kb-schema-files-server/server.py`
2. Find line: `kb_id="SCHEMA_FILES_KB_ID"`
3. Replace with your actual schema files knowledge base ID

## Step 5: Test the Configuration

1. Save the mcp.json file
2. Restart Kiro or reconnect MCP servers from the MCP Server view
3. Check that both servers appear in the MCP Server list
4. Test the schema files tools

## Troubleshooting

If the server doesn't appear:
1. Check JSON syntax is valid
2. Verify file paths are correct
3. Check server logs in Kiro MCP view
4. Test server manually: `python kb-schema-files-server/server.py`