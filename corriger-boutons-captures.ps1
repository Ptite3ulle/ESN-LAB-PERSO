$ErrorActionPreference = "Stop"

$Repo = $PSScriptRoot

$Files = @()
$Files += Join-Path $Repo "README.md"

$Docs = Join-Path $Repo "docs"
if (Test-Path $Docs) {
    $Files += Get-ChildItem $Docs -Recurse -Filter "*.md" -File | Select-Object -ExpandProperty FullName
}

foreach ($File in $Files) {
    if (-not (Test-Path $File)) { continue }

    $Content = Get-Content $File -Raw -Encoding UTF8

    $Pattern = '<summary><img src="https://img\.shields\.io/badge/([^"]+)" alt="Afficher">\s*<strong>([^<]+)</strong></summary>'

    $Content = [regex]::Replace(
        $Content,
        $Pattern,
        {
            param($m)

            $Badge = $m.Groups[1].Value
            $Titre = $m.Groups[2].Value.Trim()

            if ($Badge -match '^INCIDENT-') {
                return "<summary><strong>⚠️ INCIDENT - AFFICHER - $Titre</strong></summary>"
            }
            elseif ($Badge -match '^PREUVE_PASS-') {
                return "<summary><strong>✅ PREUVE PASS - AFFICHER - $Titre</strong></summary>"
            }
            elseif ($Badge -match '^DENY_ATTENDU-') {
                return "<summary><strong>✅ DENY ATTENDU - AFFICHER - $Titre</strong></summary>"
            }
            elseif ($Badge -match '^AVANT-') {
                return "<summary><strong>🔵 ETAT AVANT - AFFICHER - $Titre</strong></summary>"
            }
            else {
                return "<summary><strong>📸 CAPTURE - AFFICHER - $Titre</strong></summary>"
            }
        }
    )

    Set-Content -Path $File -Value $Content -Encoding UTF8
}

Write-Host ""
Write-Host "Boutons de captures corriges." -ForegroundColor Green
Write-Host "Les badges de statut du README ne sont pas modifies."
Write-Host ""
