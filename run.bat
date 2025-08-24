@echo off
echo 🌐 Global Supply Chain Risk Intelligence System
echo ================================================

echo.
echo Setting up environment...
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Please edit .env file and add your GOOGLE_API_KEY
    echo.
)

echo.
echo Choose an option:
echo 1. Run full analysis (python main.py)
echo 2. Launch dashboard (streamlit run dashboard.py)
echo 3. Test system (python test_system.py)
echo 4. Exit
echo.

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo 🚀 Running full supply chain analysis...
    python main.py
) else if "%choice%"=="2" (
    echo.
    echo 📊 Launching interactive dashboard...
    streamlit run dashboard.py
) else if "%choice%"=="3" (
    echo.
    echo 🔍 Running system tests...
    python test_system.py
) else if "%choice%"=="4" (
    echo Goodbye!
    exit
) else (
    echo Invalid choice. Please run the script again.
)

echo.
pause
