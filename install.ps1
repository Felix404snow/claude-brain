# Instala o Claude Brain no Windows. Uso (PowerShell):  .\install.ps1
# Se o Windows bloquear o script:  powershell -ExecutionPolicy Bypass -File .\install.ps1
$ErrorActionPreference = "Stop"
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $py) { Write-Host "Falta o Python 3. Instale em https://www.python.org/downloads/ (marque 'Add python.exe to PATH') e rode de novo."; exit 1 }

$bin = Join-Path $HOME ".local\bin"
$lib = Join-Path $HOME ".local\share\claude-hub"
$skills = Join-Path $HOME ".claude\skills"
foreach ($d in $bin, $lib, $skills, (Join-Path $HOME "Claude")) { New-Item -ItemType Directory -Force -Path $d | Out-Null }

Copy-Item (Join-Path $aqui "bin\*") $bin -Force
Copy-Item (Join-Path $aqui "lib\*") $lib -Force
Copy-Item (Join-Path $aqui "skills\*") $skills -Recurse -Force

# Os programas são scripts Python sem extensão: cria um .cmd para cada um
foreach ($nome in "claude-brain", "claude-hub", "segredo") {
  Set-Content -Path (Join-Path $bin "$nome.cmd") -Value "@echo off`r`npython `"%~dp0$nome`" %*" -Encoding ASCII
}

# O Claude Hub usa a biblioteca curses, que no Windows vem separada
python -m pip install --quiet --user windows-curses

# Regras do Claude (o que ele le em toda conversa): entram no seu CLAUDE.md sem apagar o que ja estava la
python (Join-Path $aqui "regras-juntar.py") (Join-Path $aqui "regras\CLAUDE.md") (Join-Path $HOME ".claude\CLAUDE.md")

# Coloca a pasta dos programas no PATH do usuario
$caminho = [Environment]::GetEnvironmentVariable("Path", "User")
if ($caminho -notlike "*$bin*") { [Environment]::SetEnvironmentVariable("Path", "$caminho;$bin", "User"); Write-Host "PATH atualizado: feche e abra o terminal." }

# Atalhos com icone no Menu Iniciar e na Area de Trabalho
Copy-Item (Join-Path $aqui "icones\*.ico") $lib -Force
$shell = New-Object -ComObject WScript.Shell
foreach ($pasta in [Environment]::GetFolderPath("Programs"), [Environment]::GetFolderPath("Desktop")) {
  if (-not $pasta -or -not (Test-Path $pasta)) { continue }
  $s = $shell.CreateShortcut((Join-Path $pasta "Claude Brain.lnk"))
  $s.TargetPath = (Join-Path $bin "claude-brain.cmd"); $s.IconLocation = (Join-Path $lib "claude-brain.ico"); $s.WindowStyle = 7; $s.Save()
  $h = $shell.CreateShortcut((Join-Path $pasta "Claude Hub.lnk"))
  $h.TargetPath = (Join-Path $bin "claude-hub.cmd"); $h.IconLocation = (Join-Path $lib "claude-hub.ico"); $h.Save()
}
Write-Host "Icones criados no Menu Iniciar e na Area de Trabalho. Para fixar embaixo: botao direito no icone > Fixar na barra de tarefas."

Write-Host "Pronto. Abra com:  claude-brain   (app)   ou   claude-hub   (conversas no terminal)"
