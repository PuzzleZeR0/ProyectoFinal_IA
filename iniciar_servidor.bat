@echo off
echo =========================================
echo Iniciando Sistema de Alerta Escolar
echo =========================================
echo.

:: Abre el navegador automáticamente
start http://127.0.0.1:8000

:: Inicia el servidor
python manage.py runserver

pause
