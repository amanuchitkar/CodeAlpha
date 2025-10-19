@echo off
echo ========================================
echo  Job Board Platform - Starting Server
echo ========================================
echo.

call venv\Scripts\activate.bat
cd job_board
python manage.py runserver

pause
