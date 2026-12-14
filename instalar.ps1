# Gera um .zip por skill em dist\ para enviar ao claude.ai
$raiz = Split-Path -Parent $MyInvocation.MyCommand.Path
New-Item -ItemType Directory -Force -Path "$raiz\dist" | Out-Null
Get-ChildItem "$raiz\skills" -Directory | ForEach-Object {
  Compress-Archive -Path $_.FullName -DestinationPath "$raiz\dist\$($_.Name).zip" -Force
  Write-Host "ok: $($_.Name).zip"
}
