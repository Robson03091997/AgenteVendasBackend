@echo off
echo ========================================
echo   Iniciando Chat WhatsApp
echo ========================================
echo.

REM Verifica se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python nao encontrado!
    echo Por favor, instale o Python primeiro.
    pause
    exit /b 1
)

REM Executa o script Python
python iniciar_chat.py

pause

