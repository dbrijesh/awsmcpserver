#!/usr/bin/env python3
"""
Quick validation script for MCP servers
"""
import subprocess
import sys
import os
from pathlib import Path

def test_server(server_path, server_name):
    """Test if a server can start without errors"""
    print(f"\nTesting {server_name}...")
    print(f"Path: {server_path}")
    
    if not os.path.exists(server_path):
        print(f"❌ Server file not found: {server_path}")
        return False
    
    try:
        # Test server import and basic startup
        result = subprocess.run(
            [sys.executable, server_path],
            input="",
            timeout=5,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(f"✅ {server_name} starts successfully")
            return True
        else:
            print(f"❌ {server_name} failed to start")
            if result.stderr:
                print(f"Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print(f"✅ {server_name} starts and waits for input (normal for MCP)")
        return True
    except Exception as e:
        print(f"❌ {server_name} error: {e}")
        return False

def main():
    """Main validation function"""
    print("MCP Server Validation")
    print("=" * 40)
    
    servers = [
        ("api-guidelines-kb-server/server.py", "API Guidelines KB Server"),
        ("kb-schema-files-server/server.py", "Schema Files KB Server")
    ]
    
    results = []
    for server_path, server_name in servers:
        success = test_server(server_path, server_name)
        results.append((server_name, success))
    
    print("\n" + "=" * 40)
    print("VALIDATION SUMMARY")
    print("=" * 40)
    
    all_passed = True
    for server_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{server_name}: {status}")
        if not success:
            all_passed = False
    
    if all_passed:
        print("\n🎉 All servers validated successfully!")
        print("\nNext steps:")
        print("1. Add schema-files-kb server to your Kiro MCP configuration")
        print("2. Update KB IDs in both servers")
        print("3. Restart Kiro or reconnect MCP servers")
    else:
        print("\n⚠️  Some servers failed validation. Check errors above.")
    
    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)