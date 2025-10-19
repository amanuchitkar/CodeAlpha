@echo off
echo ========================================
echo  Job Board Platform - Setup Script
echo ========================================
echo.

echo [1/6] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Failed to create virtual environment
    pause
    exit /b 1
)

echo [2/6] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo Failed to activate virtual environment
    pause
    exit /b 1
)

echo [3/6] Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies
    pause
    exit /b 1
)

echo [4/6] Creating .env file...
if not exist .env (
    copy .env.example .env
    echo Please update .env file with your configuration
)

echo [5/6] Running migrations...
cd job_board
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo Failed to run migrations
    pause
    exit /b 1
)

echo [6/6] Creating superuser...
echo Please create an admin account:
python manage.py createsuperuser

echo.
echo ========================================
echo  Setup completed successfully!
echo ========================================
echo.
echo To start the server, run: run.bat
echo.
pause
