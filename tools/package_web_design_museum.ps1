[CmdletBinding()]
param(
    [string]$DestinationDirectory = (Join-Path $env:USERPROFILE "Downloads")
)

$ErrorActionPreference = "Stop"

$projectRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot ".."))
$destinationRoot = [System.IO.Path]::GetFullPath($DestinationDirectory)
if (-not [System.IO.Directory]::Exists($destinationRoot)) {
    [System.IO.Directory]::CreateDirectory($destinationRoot) | Out-Null
}

$archiveStamp = Get-Date -Format "yyyy-MM-dd-HHmmss"
$archivePath = Join-Path $destinationRoot "Web-Design-Museum-Windows-macOS-$archiveStamp.zip"
if ([System.IO.File]::Exists($archivePath)) {
    throw "Refusing to overwrite existing archive: $archivePath"
}

$temporaryBase = [System.IO.Path]::GetFullPath([System.IO.Path]::GetTempPath())
$temporaryRoot = Join-Path $temporaryBase ("codex-web-design-museum-" + [guid]::NewGuid().ToString("N"))
$packageRoot = Join-Path $temporaryRoot "Web-Design-Museum"
$packageTools = Join-Path $packageRoot "tools"
$packageOutputs = Join-Path $packageRoot "outputs"
$packageVaultParent = Join-Path $packageOutputs "website_design_vault"

try {
    [System.IO.Directory]::CreateDirectory($packageTools) | Out-Null
    [System.IO.Directory]::CreateDirectory($packageOutputs) | Out-Null
    [System.IO.Directory]::CreateDirectory($packageVaultParent) | Out-Null

    Copy-Item -LiteralPath (Join-Path $projectRoot "START_HERE.md") -Destination $packageRoot
    Copy-Item -LiteralPath (Join-Path $projectRoot "START_WEB_DESIGN_MUSEUM.ps1") -Destination $packageRoot
    Copy-Item -LiteralPath (Join-Path $projectRoot "START_WEB_DESIGN_MUSEUM.command") -Destination $packageRoot

    $toolFiles = @(
        "build_web_design_museum.py",
        "verify_web_design_museum.py",
        "web_design_museum_component_atlas.js",
        "web_design_museum_component_atlas.css",
        "package_web_design_museum.ps1"
    )
    foreach ($toolFile in $toolFiles) {
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot $toolFile) -Destination $packageTools
    }

    Copy-Item -LiteralPath (Join-Path $projectRoot "outputs\web-design-museum") -Destination $packageOutputs -Recurse
    Copy-Item -LiteralPath (Join-Path $projectRoot "outputs\website_design_vault\Web Design Brain") -Destination $packageVaultParent -Recurse

    Compress-Archive -LiteralPath $packageRoot -DestinationPath $archivePath -CompressionLevel Optimal

    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $archive = [System.IO.Compression.ZipFile]::OpenRead($archivePath)
    try {
        $entryNames = @($archive.Entries | ForEach-Object { $_.FullName.Replace("\", "/") })
        $requiredEntries = @(
            "Web-Design-Museum/START_HERE.md",
            "Web-Design-Museum/START_WEB_DESIGN_MUSEUM.ps1",
            "Web-Design-Museum/START_WEB_DESIGN_MUSEUM.command",
            "Web-Design-Museum/tools/build_web_design_museum.py",
            "Web-Design-Museum/tools/verify_web_design_museum.py",
            "Web-Design-Museum/tools/web_design_museum_component_atlas.js",
            "Web-Design-Museum/tools/web_design_museum_component_atlas.css",
            "Web-Design-Museum/tools/package_web_design_museum.ps1",
            "Web-Design-Museum/outputs/web-design-museum/index.html",
            "Web-Design-Museum/outputs/web-design-museum/component-smoke-report.json",
            "Web-Design-Museum/outputs/web-design-museum/verification-report.json",
            "Web-Design-Museum/outputs/website_design_vault/Web Design Brain/Sources/_data/skiper-components.json",
            "Web-Design-Museum/outputs/website_design_vault/Web Design Brain/Sources/_data/vengeance-components.json"
        )
        $missingEntries = @($requiredEntries | Where-Object { $_ -notin $entryNames })
        if ($missingEntries.Count -gt 0) {
            throw "Archive validation failed; missing: $($missingEntries -join ', ')"
        }
        $entryCount = $archive.Entries.Count
    }
    finally {
        $archive.Dispose()
    }

    $archiveInfo = Get-Item -LiteralPath $archivePath
    $archiveHash = (Get-FileHash -LiteralPath $archivePath -Algorithm SHA256).Hash.ToLowerInvariant()
    [pscustomobject]@{
        archive = $archiveInfo.FullName
        bytes = $archiveInfo.Length
        megabytes = [math]::Round($archiveInfo.Length / 1MB, 2)
        entries = $entryCount
        sha256 = $archiveHash
        validated = $true
    }
}
finally {
    $resolvedTemporaryRoot = [System.IO.Path]::GetFullPath($temporaryRoot)
    if (
        [System.IO.Directory]::Exists($resolvedTemporaryRoot) -and
        $resolvedTemporaryRoot.StartsWith($temporaryBase, [System.StringComparison]::OrdinalIgnoreCase) -and
        [System.IO.Path]::GetFileName($resolvedTemporaryRoot).StartsWith("codex-web-design-museum-", [System.StringComparison]::Ordinal)
    ) {
        [System.IO.Directory]::Delete($resolvedTemporaryRoot, $true)
    }
}
