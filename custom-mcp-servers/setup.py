#!/usr/bin/env python3
"""
Setup script for custom MCP servers
"""
import os
import sys
import json
import shutil
from pathlib import Path


def create_new_kb_server(kb_id: str, kb_name: str, description: str, aws_region: str = "us-east-1", aws_profile: str = "brijesh"):
    """Create a new knowledge base server from template"""
    
    # Create server directory
    server_dir = f"kb-{kb_id.lower()}-server"
    server_path = Path(server_dir)
    
    if server_path.exists():
        print(f"Server directory {server_dir} already exists!")
        return False
    
    server_path.mkdir()
    
    # Copy template and customize
    template_path = Path("template-kb-server/server.py")
    new_server_path = server_path / "server.py"
    
    with open(template_path, 'r') as f:
        template_content = f.read()
    
    # Replace placeholders
    customized_content = template_content.replace(
        "YOUR_KB_ID_HERE", kb_id
    ).replace(
        "Your Knowledge Base Name", kb_name
    ).replace(
        "Description of your knowledge base content", description
    ).replace(
        "us-east-1", aws_region
    ).replace(
        "brijesh", aws_profile
    ).replace(
        "TemplateKBServer", f"KB{kb_id}Server"
    ).replace(
        "Template MCP Server for Knowledge Base", f"MCP Server for {kb_name}"
    )
    
    with open(new_server_path, 'w') as f:
        f.write(customized_content)
    
    # Make executable
    os.chmod(new_server_path, 0o755)
    
    print(f"Created new MCP server: {server_dir}")
    print(f"Server file: {new_server_path}")
    
    return True


def generate_mcp_config(servers_info: list):
    """Generate MCP configuration for Kiro"""
    
    config = {
        "mcpServers": {}
    }
    
    for server_info in servers_info:
        server_name = server_info["name"]
        server_path = server_info["path"]
        
        config["mcpServers"][server_name] = {
            "command": "python",
            "args": [str(server_path)],
            "env": {
                "PYTHONPATH": str(Path.cwd()),
                "AWS_PROFILE": server_info.get("aws_profile", "brijesh"),
                "AWS_REGION": server_info.get("aws_region", "us-east-1")
            },
            "disabled": False,
            "autoApprove": []
        }
    
    return config


def main():
    """Main setup function"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python setup.py create <kb_id> <kb_name> <description> [region] [profile]")
        print("  python setup.py list")
        print("  python setup.py config")
        return
    
    command = sys.argv[1]
    
    if command == "create":
        if len(sys.argv) < 5:
            print("Usage: python setup.py create <kb_id> <kb_name> <description> [region] [profile]")
            return
        
        kb_id = sys.argv[2]
        kb_name = sys.argv[3]
        description = sys.argv[4]
        aws_region = sys.argv[5] if len(sys.argv) > 5 else "us-east-1"
        aws_profile = sys.argv[6] if len(sys.argv) > 6 else "brijesh"
        
        create_new_kb_server(kb_id, kb_name, description, aws_region, aws_profile)
    
    elif command == "list":
        print("Available MCP servers:")
        for item in Path(".").iterdir():
            if item.is_dir() and item.name.endswith("-server") and item.name != "template-kb-server":
                server_file = item / "server.py"
                if server_file.exists():
                    print(f"  - {item.name}")
    
    elif command == "config":
        print("Generating MCP configuration...")
        
        servers = []
        for item in Path(".").iterdir():
            if item.is_dir() and item.name.endswith("-server") and item.name != "template-kb-server":
                server_file = item / "server.py"
                if server_file.exists():
                    servers.append({
                        "name": item.name.replace("-server", ""),
                        "path": server_file.absolute(),
                        "aws_profile": "brijesh",
                        "aws_region": "us-east-1"
                    })
        
        config = generate_mcp_config(servers)
        
        config_file = "mcp-config.json"
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        print(f"MCP configuration saved to {config_file}")
        print("Add this to your Kiro MCP settings:")
        print(json.dumps(config, indent=2))


if __name__ == "__main__":
    main()