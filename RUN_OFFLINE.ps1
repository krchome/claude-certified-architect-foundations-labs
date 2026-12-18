# Run from the extracted lab folder. Local Python only; no account or external services.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force evidence | Out-Null
python --version
python -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { throw 'Core tests failed; stop here.' }
foreach ($name in @('agent_loop', 'gates', 'mcp_probe', 'extract', 'context')) {
    Write-Host "`n=== $name ==="
    python -m "parcel_desk.$name" | Tee-Object -FilePath "evidence/$name.txt"
    if ($LASTEXITCODE -ne 0) { throw "$name failed; stop here." }
}
Write-Host "`nExpected failing coding exercise (separate from the core tests)"
python -m unittest exercise.test_normalize -v
if ($LASTEXITCODE -eq 0) { Write-Host 'Exercise already fixed.' }
else { Write-Host 'Expected: the starter exercise is incomplete. See live runbook.' }
