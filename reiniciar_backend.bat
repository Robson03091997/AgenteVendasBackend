@echo off
echo ========================================
echo   Reiniciando Backend
echo ========================================
echo.

REM Para processos Python na porta 8000
echo Parando processos na porta 8000...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do (
    echo Encerrando processo %%a
    taskkill /F /PID %%a >nul 2>&1
)

timeout /t 2 /nobreak >nul

echo.
echo Iniciando backend...
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

pause

