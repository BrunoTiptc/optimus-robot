@echo off
REM Start script para Optimus Robot (Windows)
REM Inicia brain-core + vision-core + frontend juntos
setlocal enabledelayedexpansion

REM Navega para o diretório do script (brain-core)
cd /d "%~dp0"

REM Cria ambiente virtual se ainda não existir
if not exist ".venv\Scripts\activate.bat" (
    python -m venv .venv
)

:MENU
cls
echo ================================================
echo Optimus Robot Launcher - Complete System
echo ================================================
echo.
echo 1) Iniciar TUDO (Docker + Vision + Frontend)
echo 2) Iniciar apenas BRAIN-CORE (Docker)
echo 3) Iniciar apenas VISION-CORE
echo 4) Rodar testes (pytest)
echo 5) Abrir frontend (index.html)
echo 6) Abrir frontend React Hologram3d
echo 7) Instalar / atualizar dependencias
echo 8) Retrain NLP model
echo 9) Sair
echo.
set /p choice=Escolha uma opcao [1-9]:

if "%choice%"=="1" goto START_ALL
if "%choice%"=="2" goto START_BRAIN
if "%choice%"=="3" goto START_VISION
if "%choice%"=="4" goto RUN_TESTS
if "%choice%"=="5" goto OPEN_FRONTEND
if "%choice%"=="6" goto OPEN_REACT_FRONTEND
if "%choice%"=="7" goto INSTALL_DEPS
if "%choice%"=="8" goto RETRAIN
if "%choice%"=="9" goto END

echo Opcao invalida. Tente novamente.
pause
goto MENU

:ACTIVATE
call ".venv\Scripts\activate.bat"
goto :eof

:INSTALL_DEPS
call :ACTIVATE
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
echo.
echo Dependencias instaladas/atualizadas.
pause
goto MENU

:START_ALL
cls
echo ================================================
echo Iniciando OPTIMUS COMPLETO
echo ================================================
echo.
echo [1/4] Docker (Redis + Brain-Core)... 
cd /d "%~dp0.."
docker compose down >nul 2>&1
docker compose up -d redis brain-core

if %ERRORLEVEL% neq 0 (
    echo ERRO: Docker falhou!
    docker compose logs brain-core
    pause
    goto MENU
)

echo [aguarde] Brain-Core inicializando... (8 segundos)
timeout /t 8 >nul

echo [2/4] Abrindo Vision-Core...
set "VISION_DIR=%~dp0..\..\vision-core"
echo Vision-Core: %VISION_DIR%

if not exist "%VISION_DIR%\venv\Scripts\python.exe" (
    echo Criando ambiente do Vision-Core...
    python -m venv "%VISION_DIR%\venv"
)

start "Optimus Vision-Core" /D "%VISION_DIR%" "%ComSpec%" /k "venv\Scripts\python.exe main.py"

timeout /t 3 >nul

echo [3/4] Abrindo Frontend HTTP Server...
start "🖥️ Optimus Frontend (5500)" cmd /k "cd /d "%~dp0..\..\HologramOptimus" && echo. && echo [FRONTEND] http://127.0.0.1:5500 && echo. && python -m http.server 5500"

timeout /t 2 >nul

echo [4/4] Abrindo navegador...
start "" "http://127.0.0.1:5500/index.html"

echo.
echo ================================================
echo ✅ OPTIMUS ONLINE!
echo ================================================
echo 🧠 Brain-Core:  http://127.0.0.1:8000/health
echo 👁️  Vision-Core: Rodando (janela separada)
echo 🖥️  Frontend:     http://127.0.0.1:5500
echo.
pause
goto MENU

:START_BRAIN
set REDIS_URL=redis://localhost:6379
set "KEY_PATH=%~dp0optimus-key.json"
if exist "%KEY_PATH%" (
    set "GOOGLE_APPLICATION_CREDENTIALS=%KEY_PATH%"
)

echo Iniciando BRAIN-CORE em nova janela...
cd /d "%~dp0.."
docker compose up redis brain-core

goto MENU

:START_VISION
echo.
echo ================================================
echo Iniciando VISION-CORE
echo ================================================
echo.

set "VISION_DIR=%~dp0..\..\vision-core"

echo [VISION] Diretorio:
echo %VISION_DIR%
echo.

if not exist "%VISION_DIR%\venv\Scripts\python.exe" (
    echo ERRO: Ambiente virtual do Vision-Core nao encontrado!
    echo.
    echo Esperado:
    echo %VISION_DIR%\venv\Scripts\python.exe
    echo.
    pause
    goto MENU
)

echo [VISION] Iniciando camera + reconhecimento facial...
echo.

start "Optimus Vision-Core" cmd /k "cd /d "%VISION_DIR%" && "%VISION_DIR%\venv\Scripts\python.exe" main.py"

echo.
echo [VISION] Janela do Vision-Core foi iniciada.
echo.
pause
goto MENU

:OPEN_REACT_FRONTEND
set "REACT_DIR=%~dp0..\..\Hologram3d\Hologram3d\meu-projeto"
if exist "%REACT_DIR%\package.json" (
  start "Optimus React Frontend" cmd /k "cd /d %REACT_DIR% && npm install && npm run dev"
) else (
  echo AVISO: nao encontrou frontend React em %REACT_DIR%
)
pause
goto MENU

:RETRAIN
call :ACTIVATE
echo.
echo [SISTEMA] Recarregando / treinando o modelo NLP local...
set "PYTHONPATH=%~dp0"
python -c "from app.services.nlp_model import optimus_nlp; optimus_nlp.train(); print('retrain done')"
if %ERRORLEVEL% equ 0 (
  echo [SISTEMA] Retrain concluido com sucesso.
) else (
  echo [SISTEMA] Erro ao executar retrain. Codigo: %ERRORLEVEL%
)
pause
goto MENU

:END
endlocal
exit /b