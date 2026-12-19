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

# Regras do Claude: não apaga as suas se já existirem
$regras = Join-Path $HOME ".claude\CLAUDE.md"
if (Test-Path $regras) {
  Copy-Item (Join-Path $aqui "regras\CLAUDE.md") (Join-Path $HOME ".claude\CLAUDE.brain.md") -Force
  Write-Host "Voce ja tem um CLAUDE.md. As regras do Brain ficaram em .claude\CLAUDE.brain.md: copie o que quiser."
} else { Copy-Item (Join-Path $aqui "regras\CLAUDE.md") $regras }

# Coloca a pasta dos programas no PATH do usuario
$caminho = [Environment]::GetEnvironmentVariable("Path", "User")
if ($caminho -notlike "*$bin*") { [Environment]::SetEnvironmentVariable("Path", "$caminho;$bin", "User"); Write-Host "PATH atualizado: feche e abra o terminal." }

# Atalho no Menu Iniciar
$atalho = Join-Path ([Environment]::GetFolderPath("Programs")) "Claude Brain.lnk"
$s = (New-Object -ComObject WScript.Shell).CreateShortcut($atalho)
$s.TargetPath = (Join-Path $bin "claude-brain.cmd"); $s.WindowStyle = 7; $s.Save()

Write-Host "Pronto. Abra com:  claude-brain   (app)   ou   claude-hub   (conversas no terminal)"
