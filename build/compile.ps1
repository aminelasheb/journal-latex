param([string]$TexBin)

$ErrorActionPreference = 'Stop'
$taskRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
if (-not $TexBin) {
    $compiler = Get-Command pdflatex.exe -ErrorAction SilentlyContinue
    if ($compiler) {
        $TexBin = Split-Path -Parent $compiler.Source
    } elseif ($env:LOCALAPPDATA) {
        $TexBin = Join-Path $env:LOCALAPPDATA 'Programs/MiKTeX/miktex/bin/x64'
    }
}
if (-not $TexBin -or
    -not (Test-Path -LiteralPath (Join-Path $TexBin 'pdflatex.exe')) -or
    -not (Test-Path -LiteralPath (Join-Path $TexBin 'bibtex.exe'))) {
    throw 'Install MiKTeX with pdfLaTeX and BibTeX on PATH, or supply -TexBin with their directory.'
}
$buildRoot = Join-Path $taskRoot 'build'
# Preserve old generated files, including root artifacts that can shadow build output.
$archive = Join-Path $buildRoot ('compile-history\' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $archive -Force | Out-Null
foreach ($location in @($taskRoot, $buildRoot)) {
    $name = if ($location -eq $taskRoot) { 'root' } else { 'build' }
    $destination = Join-Path $archive $name
    New-Item -ItemType Directory -Path $destination -Force | Out-Null
    foreach ($extension in @('aux','bbl','blg','out','log','pdf','fls','toc','lof','lot')) {
        $artifact = Join-Path $location ('main.' + $extension)
        if (Test-Path -LiteralPath $artifact) {
            Move-Item -LiteralPath $artifact -Destination $destination
        }
    }
}
$oldTexInputs = $env:TEXINPUTS
$oldBibInputs = $env:BIBINPUTS
Push-Location -LiteralPath $buildRoot
try {
    # All readers/writers use build first; source lookup falls back to the project root.
    # Trailing separator retains MiKTeX's installed packages and bibliography styles.
    $env:TEXINPUTS = ".;$taskRoot;"
    $env:BIBINPUTS = ".;$taskRoot;"
    & "$texBin\pdflatex.exe" -recorder -interaction=nonstopmode -halt-on-error -file-line-error (Join-Path $taskRoot 'main.tex')
    if ($LASTEXITCODE -ne 0) { throw 'First LaTeX pass failed' }
    & "$texBin\bibtex.exe" main
    if ($LASTEXITCODE -ne 0) { throw 'BibTeX failed' }
    $stable = $false
    for ($pass = 1; $pass -le 5; $pass++) {
        $before = (Get-FileHash -LiteralPath 'main.aux').Hash
        & "$texBin\pdflatex.exe" -recorder -interaction=nonstopmode -halt-on-error -file-line-error (Join-Path $taskRoot 'main.tex')
        if ($LASTEXITCODE -ne 0) { throw 'LaTeX reference pass failed' }
        $after = (Get-FileHash -LiteralPath 'main.aux').Hash
        if ($before -eq $after) { $stable = $true; break }
    }
    if (-not $stable) { throw 'Reference resolution did not converge' }
    $log = Get-Content -LiteralPath 'main.log' -Raw
    if ($log -match 'undefined references|undefined citations|Citation .*undefined|multiply defined|Rerun to get') {
        throw 'Unresolved or unstable LaTeX references'
    }
    Copy-Item -LiteralPath 'main.pdf' -Destination (Join-Path $taskRoot 'MALIN_Journal.pdf') -Force
}
finally {
    $env:TEXINPUTS = $oldTexInputs
    $env:BIBINPUTS = $oldBibInputs
    Pop-Location
}
