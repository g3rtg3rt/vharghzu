# Install the Vhargh'zu skill into Claude Code (Windows / PowerShell).
# Copies skill\vharghzu\ -> $env:CLAUDE_CONFIG_DIR (or ~\.claude)\skills\vharghzu
# Usage:  powershell -ExecutionPolicy Bypass -File install.ps1
$ErrorActionPreference = 'Stop'

$src = Join-Path $PSScriptRoot 'skill\vharghzu'
$base = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $HOME '.claude' }
$dest = Join-Path $base 'skills\vharghzu'

if (-not (Test-Path (Join-Path $src 'SKILL.md'))) {
    Write-Error "$src\SKILL.md not found (run build.py first, or clone the whole repo)."
}

New-Item -ItemType Directory -Force -Path (Join-Path $base 'skills') | Out-Null
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
Copy-Item -Recurse $src $dest

Write-Host "Installed the Vhargh'zu skill to:"
Write-Host "  $dest"
Write-Host ""
Write-Host "Restart Claude Code (or reload skills) and invoke it with:  /vharghzu"
