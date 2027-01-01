#requires -Version 5.1
<#
.SYNOPSIS
    Installs the developer-systems-studio skill globally for supported AI agents on Windows.

.DESCRIPTION
    Copies .agents/skills/developer-systems-studio to the per-agent skill directory under $HOME.

.PARAMETER Target
    Target agent to install to. One of:
      antigravity, claude (alias claude-code), codex, cursor,
      vscode (aliases copilot, vscode-copilot), opencode,
      gemini (alias gemini-cli), windsurf, or all.
    Default: all. Case-insensitive.

.PARAMETER DryRun
    Print planned actions without modifying files.

.PARAMETER Uninstall
    Remove the installed skill folder(s) for the selected target(s) instead of installing.

.EXAMPLE
    .\install-global-windows.ps1 -Target all
    Installs the skill for all 8 agents.

.EXAMPLE
    .\install-global-windows.ps1 -Target claude -DryRun
    Previews what would be installed for Claude Code only.

.EXAMPLE
    .\install-global-windows.ps1 -Target windsurf -Uninstall
    Removes the skill from the Windsurf destination.
#>
[CmdletBinding()]
param(
    [Parameter()]
    [string]
    $Target = 'all',

    [switch]
    $DryRun,

    [switch]
    $Uninstall
)

$ErrorActionPreference = 'Stop'

###############################################################################
# Constants
###############################################################################
$SKILL_NAME = 'developer-systems-studio'

if (-not $PSScriptRoot) {
    $PSScriptRoot = $PWD.Path
}
$SOURCE_DIR = Join-Path $PSScriptRoot '.agents/skills/developer-systems-studio'

# Canonical target key -> destination directory (under $HOME).
$DEST_MAP = [ordered]@{
    antigravity = "$HOME\.gemini\antigravity\skills\$SKILL_NAME"
    claude      = "$HOME\.claude\skills\$SKILL_NAME"
    codex       = "$HOME\.codex\skills\$SKILL_NAME"
    cursor      = "$HOME\.cursor\skills\$SKILL_NAME"
    vscode      = "$HOME\.copilot\skills\$SKILL_NAME"
    opencode    = "$HOME\.config\opencode\skills\$SKILL_NAME"
    gemini      = "$HOME\.gemini\skills\$SKILL_NAME"
    windsurf    = "$HOME\.codeium\windsurf\skills\$SKILL_NAME"
}

# Raw alias -> canonical target key.
$ALIAS_MAP = [ordered]@{
    antigravity     = 'antigravity'
    claude          = 'claude'
    'claude-code'   = 'claude'
    codex           = 'codex'
    cursor          = 'cursor'
    vscode          = 'vscode'
    copilot         = 'vscode'
    'vscode-copilot'= 'vscode'
    opencode        = 'opencode'
    gemini          = 'gemini'
    'gemini-cli'    = 'gemini'
    windsurf        = 'windsurf'
    all             = 'all'
}

$VALID_TARGET_LIST = ($ALIAS_MAP.Keys -join ', ')

###############################################################################
# Helpers
###############################################################################
function Show-Usage {
    Write-Host @"
Usage: install-global-windows.ps1 [-Target <name>] [-DryRun] [-Uninstall]

Installs the developer-systems-studio skill globally for supported AI agents.
Source: .agents\skills\developer-systems-studio

Parameters:
  -Target <name>   Target agent (case-insensitive). One of:
                     antigravity, claude (claude-code), codex, cursor,
                     vscode (copilot, vscode-copilot), opencode,
                     gemini (gemini-cli), windsurf, or all.
                     Default: all
  -DryRun          Print planned actions without modifying files.
  -Uninstall       Remove the installed skill folder for the selected target(s).

Destination paths (all under \$HOME):
  antigravity   \$HOME\.gemini\antigravity\skills\developer-systems-studio
  claude        \$HOME\.claude\skills\developer-systems-studio
  codex         \$HOME\.codex\skills\developer-systems-studio
  cursor        \$HOME\.cursor\skills\developer-systems-studio
  vscode        \$HOME\.copilot\skills\developer-systems-studio
  opencode      \$HOME\.config\opencode\skills\developer-systems-studio
  gemini        \$HOME\.gemini\skills\developer-systems-studio
  windsurf      \$HOME\.codeium\windsurf\skills\developer-systems-studio
"@
}

function Normalize-Target {
    <# Maps a raw target alias to its canonical key; returns $null if unknown. #>
    param([string]$Raw)
    $lower = $Raw.ToLowerInvariant()
    if ($ALIAS_MAP.Contains($lower)) {
        return $ALIAS_MAP[$lower]
    }
    return $null
}

function Destination-For {
    param([string]$Key)
    return $DEST_MAP[$Key]
}

function List-Targets-For {
    param([string]$Requested)
    if ($Requested -eq 'all') {
        return @('antigravity','claude','codex','cursor','vscode','opencode','gemini','windsurf')
    }
    return @($Requested)
}

# Safety guard: refuse to delete unless the leaf name is developer-systems-studio
# and the path is neither empty nor $HOME nor a drive root.
function Assert-SafeDeletePath {
    param([string]$Path)
    if ([string]::IsNullOrEmpty($Path)) {
        throw "Refusing to delete an empty path."
    }
    $leaf = Split-Path $Path -Leaf
    if ($leaf -ne $SKILL_NAME) {
        throw "Refusing to delete path whose leaf is not '${SKILL_NAME}': ${Path}"
    }
    if ($Path -eq $HOME) {
        throw "Refusing to delete $HOME."
    }
    $root = Split-Path $Path -Parent
    if ([string]::IsNullOrEmpty($root) -or $root -eq '\') {
        throw "Refusing to delete a drive root: ${Path}"
    }
}

function Confirm-Source {
    $skillMd = Join-Path $SOURCE_DIR 'SKILL.md'
    if (-not (Test-Path $skillMd -PathType Leaf)) {
        Write-Error "Source skill not found: ${skillMd}`nRun this script from the repository root so that .agents\skills\developer-systems-studio\SKILL.md exists."
    }
}

function Install-Target {
    param([string]$Key)
    $dest = Destination-For $Key
    if ($DryRun) {
        Write-Host "[dry-run] Would install ${SKILL_NAME} to ${dest}"
        return
    }
    if ((Test-Path $dest -PathType Container) -or (Test-Path $dest -PathType Leaf)) {
        Assert-SafeDeletePath $dest
        Remove-Item -Path $dest -Recurse -Force
    }
    $parent = Split-Path $dest -Parent
    if (-not (Test-Path $parent -PathType Container)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }
    Copy-Item -Path (Join-Path $SOURCE_DIR '*') -Destination $dest -Recurse -Force
    Write-Host "Installed ${SKILL_NAME} -> ${dest}"
}

function Uninstall-Target {
    param([string]$Key)
    $dest = Destination-For $Key
    if ($DryRun) {
        Write-Host "[dry-run] Would remove ${dest}"
        return
    }
    if ((Test-Path $dest -PathType Container) -or (Test-Path $dest -PathType Leaf)) {
        Assert-SafeDeletePath $dest
        Remove-Item -Path $dest -Recurse -Force
        Write-Host "Removed ${dest}"
    }
    else {
        Write-Host "Not present (skipped): ${dest}"
    }
}

###############################################################################
# Main
###############################################################################
Confirm-Source

$canonical = Normalize-Target $Target
if (-not $canonical) {
    Write-Error "Unknown target: ${Target}`nValid targets: ${VALID_TARGET_LIST}"
}

if ($Uninstall -and $DryRun) {
    Write-Host "=== Dry-run: uninstall ${SKILL_NAME} for target '${canonical}' ==="
}
elseif ($Uninstall) {
    Write-Host "=== Uninstall ${SKILL_NAME} for target '${canonical}' ==="
}
elseif ($DryRun) {
    Write-Host "=== Dry-run: install ${SKILL_NAME} for target '${canonical}' ==="
}
else {
    Write-Host "=== Install ${SKILL_NAME} for target '${canonical}' ==="
}

$targets = List-Targets-For $canonical
foreach ($key in $targets) {
    if ($Uninstall) {
        Uninstall-Target $key
    }
    else {
        Install-Target $key
    }
}

Write-Host "=== Done ==="
