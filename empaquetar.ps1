# [Semana 31] Genera dist\SistemaGestion\ con el .exe, config.ini y la carpeta sql\
Set-Location $PSScriptRoot
.\.venv\Scripts\python.exe -m PyInstaller --noconfirm --onedir --windowed `
  --name "SistemaGestion" `
  --icon "src/assets/icons/app_icon.ico" `
  --paths "src" `
  --add-data "src/assets;assets" `
  --collect-all mysql.connector `
  src/main.py
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$entrega = "dist\SistemaGestion"
$config = if (Test-Path "config.ini") { "config.ini" } else { "config.example.ini" }
Copy-Item $config "$entrega\config.ini"
New-Item -ItemType Directory -Force "$entrega\sql" | Out-Null
Copy-Item "sql\procedimientos_bodega.sql" "$entrega\sql\01_script_completo.sql"
Copy-Item "sql\02_usuario_remoto.sql" "$entrega\sql\"
Write-Output "Listo: $entrega\SistemaGestion.exe"
