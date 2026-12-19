# Baixa e instala o Claude Brain com um comando só (Windows, no PowerShell):
#   irm https://raw.githubusercontent.com/Felix404snow/claude-brain/main/get.ps1 | iex
$ErrorActionPreference = "Stop"
$repo = if ($env:CLAUDE_BRAIN_REPO) { $env:CLAUDE_BRAIN_REPO } else { "Felix404snow/claude-brain" }
$tmp = Join-Path $env:TEMP ("claude-brain-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Path $tmp | Out-Null
Write-Host "Baixando o Claude Brain..."
Invoke-WebRequest "https://github.com/$repo/archive/refs/heads/main.zip" -OutFile (Join-Path $tmp "cb.zip") -UseBasicParsing
Expand-Archive (Join-Path $tmp "cb.zip") -DestinationPath $tmp
$pasta = Get-ChildItem $tmp -Directory | Select-Object -First 1
powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $pasta.FullName "install.ps1")
Remove-Item $tmp -Recurse -Force
