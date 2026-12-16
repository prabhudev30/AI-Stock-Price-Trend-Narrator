$ErrorActionPreference = "Stop"
$path = Join-Path $PSScriptRoot "app.py"
$content = [System.IO.File]::ReadAllText($path)

$old = 'st.markdown(result) if valid else st.error(result)'
$new = @"
if valid:
    st.markdown(result)
else:
    st.error(result)
"@

$count = ([regex]::Matches($content, [regex]::Escape($old))).Count
if ($count -ne 2) {
    Write-Host "STOP: Expected 2 matches, found $count."
    exit 1
}

$content = [regex]::Replace(
    $content,
    '(?m)^(\s*)st\.markdown\(result\) if valid else st\.error\(result\)$',
    '$1if valid:' + "`r`n" + '$1    st.markdown(result)' + "`r`n" + '$1else:' + "`r`n" + '$1    st.error(result)'
)

[System.IO.File]::WriteAllText($path, $content, [System.Text.UTF8Encoding]::new($false))
Write-Host "PASS: Both statements replaced."
