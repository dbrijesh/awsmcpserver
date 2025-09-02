# PowerShell script to merge schema files KB server into Kiro MCP configuration

$mcpConfigPath = "C:\Users\pc\.kiro\settings\mcp.json"
$schemaConfigPath = ".\schema-files-mcp-config.json"

Write-Host "Merging Schema Files KB server into Kiro MCP configuration..."

# Read existing MCP configuration
if (Test-Path $mcpConfigPath) {
    Write-Host "Reading existing MCP configuration..."
    $existingConfig = Get-Content $mcpConfigPath | ConvertFrom-Json
    Write-Host "Current servers:" ($existingConfig.mcpServers | Get-Member -MemberType NoteProperty | Select-Object -ExpandProperty Name)
} else {
    Write-Host "Creating new MCP configuration..."
    $existingConfig = @{
        mcpServers = @{}
    }
}

# Read schema files configuration
Write-Host "Reading schema files configuration..."
$schemaConfig = Get-Content $schemaConfigPath | ConvertFrom-Json

# Merge configurations
Write-Host "Merging configurations..."
foreach ($serverName in ($schemaConfig.mcpServers | Get-Member -MemberType NoteProperty | Select-Object -ExpandProperty Name)) {
    $existingConfig.mcpServers | Add-Member -MemberType NoteProperty -Name $serverName -Value $schemaConfig.mcpServers.$serverName -Force
    Write-Host "Added server: $serverName"
}

# Create backup
$backupPath = "$mcpConfigPath.backup.$(Get-Date -Format 'yyyyMMdd-HHmmss')"
if (Test-Path $mcpConfigPath) {
    Copy-Item $mcpConfigPath $backupPath
    Write-Host "Backup created: $backupPath"
}

# Write merged configuration
Write-Host "Writing merged configuration..."
$existingConfig | ConvertTo-Json -Depth 10 | Set-Content $mcpConfigPath

Write-Host "Configuration merged successfully!"
Write-Host "Schema Files KB server added to MCP configuration."

# Display final configuration
Write-Host "`nFinal MCP configuration:"
Get-Content $mcpConfigPath

Write-Host "`nNext steps:"
Write-Host "1. Restart Kiro or reconnect MCP servers"
Write-Host "2. Update the KB ID in kb-schema-files-server/server.py"
Write-Host "3. Test the server connection"