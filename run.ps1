# PowerShell launcher for PDF Chatbot RAG Assistant
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host "===================================================" -ForegroundColor Cyan
Write-Host " Starting PDF Chatbot RAG Assistant..." -ForegroundColor Cyan
Write-Host "===================================================" -ForegroundColor Cyan

$VenvActivate = Join-Path $ScriptDir "venv\Scripts\Activate.ps1"
if (-not (Test-Path $VenvActivate)) {
    Write-Error "Virtual environment not found in $ScriptDir\venv"
    exit 1
}

& $VenvActivate
Write-Host "Virtual environment activated." -ForegroundColor Green
Write-Host "Starting Streamlit on http://localhost:8501 ..." -ForegroundColor Green
streamlit run app.py
