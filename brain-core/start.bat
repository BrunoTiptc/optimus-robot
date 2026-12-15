@echo off
REM Launcher do Optimus Robot
setlocal enabledelayedexpansion

cd /d "%~sdp0"
set "COMPOSE_PROJECT_NAME=optimus-robot"

if not exist "%~sdp0.venv\Scripts\activate.bat" (
    echo Criando ambiente virtual...
    py -3.12 -m venv "%~sdp0.venv" >nul 2>&1
    if errorlevel 1 py -3.11 -m venv "%~sdp0.venv" >nul 2>&1
    if errorlevel 1 python -m venv "%~sdp0.venv"
)

:MENU
cls
echo ================================================
echo Optimus Robot Launcher
echo ================================================
echo.
echo 1) Iniciar TUDO
echo 2) Iniciar apenas BRAIN-CORE
echo 3) Iniciar apenas VISION-CORE
echo 4) Rodar todos os testes
echo 5) Abrir frontend
echo 6) Abrir frontend React Hologram3d
echo 7) Instalar dependencias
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

echo.
echo Opcao invalida.
pause
goto MENU


:ACTIVATE
if not exist "%~sdp0.venv\Scripts\activate.bat" (
    echo Ambiente virtual nao encontrado.
    echo Criando ambiente virtual...
    py -3.12 -m venv "%~sdp0.venv" >nul 2>&1
    if errorlevel 1 py -3.11 -m venv "%~sdp0.venv" >nul 2>&1
    if errorlevel 1 python -m venv "%~sdp0.venv"
)

call "%~sdp0.venv\Scripts\activate.bat"
goto :eof


:CHECK_PYTHON
python -c "import sys; sys.exit(0 if sys.version_info[:2] in ((3, 11), (3, 12)) else 1)"
if errorlevel 1 (
    echo.
    echo Versao Python nao suportada para as dependencias fixadas.
    echo Apague brain-core\.venv e recrie com Python 3.11 ou 3.12.
    exit /b 1
)
exit /b 0


:INSTALL_DEPS
cls
echo ================================================
echo Instalando dependencias de desenvolvimento
echo ================================================
echo.

call :ACTIVATE

call :CHECK_PYTHON
if errorlevel 1 (
    pause
    goto MENU
)

python -m pip install --upgrade pip
python -m pip install -r "%~sdp0requirements-dev.txt"

echo.
if %ERRORLEVEL% equ 0 (
    echo Dependencias instaladas com sucesso.
) else (
    echo Erro ao instalar dependencias.
)

pause
goto MENU


:RUN_TESTS
cls
echo ================================================
echo Executando todos os testes do Optimus Robot
echo ================================================
echo.
echo Testes unitarios:
echo - EventService
echo - Vision Handler
echo - AI Service
echo - Rotas do Holograma
echo.
echo Testes de integracao:
echo - Redis Pub/Sub
echo.
echo O resultado detalhado sera exibido abaixo.
echo.

call :ACTIVATE
cd /d "%~sdp0.."

python -m pytest -c pyteste.ini -v --tb=short

echo.
echo ================================================
if %ERRORLEVEL% equ 0 (
    echo SUCESSO: todos os testes foram aprovados.
    echo Resultado esperado: 8 passed
) else (
    echo ERRO: alguns testes falharam.
)
echo ================================================

pause
goto MENU


:START_ALL
cls
echo ================================================
echo Iniciando sistema completo
echo ================================================
echo.

cd /d "%~sdp0.."

echo Iniciando Redis e Brain-Core...
docker compose down >nul 2>&1
if exist "%~sdp0optimus-key.json" (
    docker compose -f docker-compose.yml -f docker-compose.firebase.yml up -d --build redis brain-core
) else (
    docker compose up -d --build redis brain-core
)

if %ERRORLEVEL% neq 0 (
    echo Erro ao iniciar Docker.
    docker compose logs brain-core
    pause
    goto MENU
)

echo Aguardando Brain-Core...
timeout /t 8 >nul

set "VISION_DIR=%~sdp0..\..\vision-core"

if not exist "%VISION_DIR%\venv\Scripts\python.exe" (
    echo Ambiente do Vision-Core nao encontrado.
    echo Caminho esperado:
    echo %VISION_DIR%\venv\Scripts\python.exe
    echo.
    echo Configure o ambiente executando:
    echo powershell -ExecutionPolicy Bypass -File "%VISION_DIR%\setup.ps1"
    echo Ou escolha a opcao 2 para iniciar somente o Brain-Core.
    pause
    goto MENU
)

"%VISION_DIR%\venv\Scripts\python.exe" -c "import sys; sys.exit(0 if all(ord(c) < 128 for c in sys.prefix) else 1)"
if errorlevel 1 (
    echo O caminho do ambiente Vision-Core contem caracteres nao ASCII.
    echo O dlib nao consegue abrir os modelos nesse caminho no Windows.
    echo Execute o setup.ps1 atualizado para reinstalar via caminho curto do Windows.
    pause
    goto MENU
)

echo Iniciando Vision-Core...
start "Optimus Vision-Core" /D "%VISION_DIR%" "%ComSpec%" /k "venv\Scripts\python.exe main.py"

timeout /t 3 >nul

echo Iniciando frontend...
start "Optimus Frontend" cmd /k "cd /d "%~sdp0..\..\HologramOptimus" && python -m http.server 5500"

timeout /t 2 >nul

start "" "http://127.0.0.1:5500/index.html"

echo.
echo ================================================
echo Optimus iniciado
echo ================================================
echo Brain-Core: http://127.0.0.1:8000/health
echo Frontend:   http://127.0.0.1:5500
echo.

pause
goto MENU


:START_BRAIN
cls
echo ================================================
echo Iniciando Brain-Core
echo ================================================
echo.

set "REDIS_URL=redis://localhost:6379"
set "KEY_PATH=%~sdp0optimus-key.json"

if exist "%KEY_PATH%" (
    set "GOOGLE_APPLICATION_CREDENTIALS=%KEY_PATH%"
)

cd /d "%~sdp0.."

if exist "%~sdp0optimus-key.json" (
    docker compose -f docker-compose.yml -f docker-compose.firebase.yml up --build redis brain-core
) else (
    docker compose up --build redis brain-core
)

pause
goto MENU


:START_VISION
cls
echo ================================================
echo Iniciando Vision-Core
echo ================================================
echo.

set "VISION_DIR=%~sdp0..\..\vision-core"

if not exist "%VISION_DIR%\venv\Scripts\python.exe" (
    echo Ambiente virtual do Vision-Core nao encontrado.
    echo Caminho esperado:
    echo %VISION_DIR%\venv\Scripts\python.exe
    pause
    goto MENU
)

start "Optimus Vision-Core" cmd /k "cd /d "%VISION_DIR%" && "%VISION_DIR%\venv\Scripts\python.exe" main.py"

echo Vision-Core iniciado.
pause
goto MENU


:OPEN_FRONTEND
cls
echo Abrindo frontend...

start "" "http://127.0.0.1:5500/index.html"

pause
goto MENU


:OPEN_REACT_FRONTEND
cls

set "REACT_DIR=%~sdp0..\..\Hologram3d\Hologram3d\meu-projeto"

if exist "%REACT_DIR%\package.json" (
    start "Optimus React Frontend" cmd /k "cd /d "%REACT_DIR%" && npm install && npm run dev"
) else (
    echo Frontend React nao encontrado:
    echo %REACT_DIR%
)

pause
goto MENU


:RETRAIN
cls
echo ================================================
echo Executando retrain do modelo NLP
echo ================================================
echo.

call :ACTIVATE

set "PYTHONPATH=%~sdp0"

python -c "from app.services.nlp_model import optimus_nlp; optimus_nlp.train(); print('retrain concluido')"

if %ERRORLEVEL% equ 0 (
    echo Retrain concluido com sucesso.
) else (
    echo Erro ao executar retrain.
)

pause
goto MENU


:END
endlocal
exit /b