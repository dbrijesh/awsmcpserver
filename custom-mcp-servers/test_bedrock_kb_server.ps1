# PowerShell script to test different bedrock-kb-retrieval-mcp-server package names

Write-Host "Testing Bedrock KB Retrieval MCP Server Package Names" -ForegroundColor Green
Write-Host "=" * 60

$packageNames = @(
    "bedrock-kb-retrieval-mcp-server",
    "awslabs.bedrock-kb-retrieval-mcp-server", 
    "awslabs/bedrock-kb-retrieval-mcp-server",
    "git+https://github.com/awslabs/bedrock-kb-retrieval-mcp-server.git"
)

foreach ($package in $packageNames) {
    Write-Host "`nTesting package: $package" -ForegroundColor Yellow
    
    try {
        $result = uvx $package --help 2>&1
        if ($LASTEXITCODE -eq 0) {
            Write-Host "✅ SUCCESS: $package works!" -ForegroundColor Green
            Write-Host "Use this in your MCP configuration:" -ForegroundColor Cyan
            Write-Host "  `"args`": [`"$package`"]" -ForegroundColor White
            break
        } else {
            Write-Host "❌ FAILED: $package" -ForegroundColor Red
        }
    } catch {
        Write-Host "❌ ERROR: $package - $($_.Exception.Message)" -ForegroundColor Red
    }
}

Write-Host "`n" + "=" * 60
Write-Host "If none work, the package might not be available via uvx." -ForegroundColor Yellow
Write-Host "Consider using the custom servers we created instead." -ForegroundColor Yellow