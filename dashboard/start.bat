@echo off
title NomoreFogos Dashboard
echo.
echo  ========================================
echo    NomoreFogos - Dashboard de Detecao
echo  ========================================
echo.

cd /d "%~dp0"

:: ── Verificar Node.js ─────────────────────────────────────────────────────────
where node >nul 2>&1
if errorlevel 1 (
    echo  [AVISO] Node.js nao encontrado.
    echo  Sem servidor RTMP - instala Node.js em nodejs.org
    echo.
    goto :start_flask
)

:: ── Instalar node-media-server se necessario ──────────────────────────────────
echo  A verificar servidor RTMP...
call npm list -g node-media-server --depth=0 >nul 2>&1
if errorlevel 1 (
    echo  A instalar node-media-server ^(so na primeira vez^)...
    call npm install -g node-media-server
    if errorlevel 1 (
        echo  [ERRO] Falha ao instalar. Tenta: npm install -g node-media-server
        echo.
        goto :start_flask
    )
    echo  Instalado com sucesso.
    echo.
)

:: ── Verificar se a porta 1935 ja esta ocupada ─────────────────────────────────
netstat -an 2>nul | find ":1935 " >nul 2>&1
if not errorlevel 1 (
    echo  Servidor RTMP ja esta activo na porta 1935.
    echo.
    goto :start_flask
)

:: ── Iniciar servidor RTMP em janela separada ──────────────────────────────────
echo  A iniciar servidor RTMP na porta 1935...
echo  Aguarde, isto pode demorar alguns segundos...
start /MIN "NomoreFogos RTMP Server" cmd /k npx node-media-server
timeout /t 3 /nobreak >nul
echo  Servidor RTMP iniciado.
echo.

:start_flask
:: ── Iniciar dashboard Flask ───────────────────────────────────────────────────
echo  A iniciar dashboard em http://localhost:5000
echo.
python app.py

if errorlevel 1 (
    echo.
    echo  A instalar dependencias Python...
    call pip install flask ultralytics opencv-python numpy
    echo.
    python app.py
)

pause
