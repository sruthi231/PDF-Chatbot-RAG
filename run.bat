@echo off
title PDF Chatbot RAG Assistant
cd /d "%~dp0"

echo ===================================================
echo  Starting PDF Chatbot RAG Assistant...
echo ===================================================

if not exist "venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found in %~dp0venv!
    pause
    exit /b 1
)

call venv\Scripts\activate.bat
echo Virtual environment activated.
echo Starting Streamlit on http://localhost:8501 ...
echo.
streamlit run app.py

pause
