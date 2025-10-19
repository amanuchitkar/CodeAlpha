@echo off
echo ====================================
echo Starting URL Shortener Application
echo ====================================
echo.

echo Activating virtual environment...
call venv\Scripts\activate.bat

if not exist venv\Scripts\activate.bat (
    echo Error: Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

echo.
echo Starting Flask server...
echo Open your browser and go to: http://127.0.0.1:5000
echo Press Ctrl+C to stop the server
echo.

python app.py
