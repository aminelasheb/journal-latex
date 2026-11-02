$ErrorActionPreference = 'Stop'
$taskRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..'))
$texBin = 'C:\Users\lasheb\AppData\Local\Programs\MiKTeX\miktex\bin\x64'
Set-Location -LiteralPath $taskRoot
$env:TEXINPUTS = "$taskRoot;$env:TEXINPUTS"
$env:BIBINPUTS = "$taskRoot;$env:BIBINPUTS"
& "$texBin\pdflatex.exe" -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
if ($LASTEXITCODE -ne 0) { throw 'First LaTeX pass failed' }
& "$texBin\bibtex.exe" build/main
if ($LASTEXITCODE -ne 0) { throw 'BibTeX failed' }
& "$texBin\pdflatex.exe" -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
if ($LASTEXITCODE -ne 0) { throw 'Second LaTeX pass failed' }
& "$texBin\pdflatex.exe" -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
if ($LASTEXITCODE -ne 0) { throw 'Final LaTeX pass failed' }
Copy-Item -LiteralPath (Join-Path $taskRoot 'build\main.pdf') -Destination (Join-Path $taskRoot 'MALIN_Journal.pdf') -Force
