
$ErrorActionPreference = "Stop"

$path = Join-Path $PSScriptRoot "app.py"
$backup = Join-Path $PSScriptRoot "backups\before-display-fix_20261214_140707\app.py"

if (-not (Test-Path $backup)) {
    Write-Host "STOP: Backup missing."
    exit 1
}

$content = [System.IO.File]::ReadAllText($path)
$old = '                st.markdown(result) if valid else st.error(result)'
$new = @'
                if valid:
                    st.markdown(result)
                else:
                    st.error(result)
'@

$count = ([regex]::Matches($content, [regex]::Escape($old))).Count

if ($count -ne 2) {
    Write-Host "STOP: Expected 2 matches, found $count. No changes made."
    exit 1
}

$content = $content.Replace($old, $new)
[System.IO.File]::WriteAllText($path, $content, [System.Text.UTF8Encoding]::new($false))

Write-Host "PASS: Both display statements fixed."
