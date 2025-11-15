@echo off
:: Активация виртуального окружения
call venv\Scripts\activate.bat

:: Запуск сервера
python manage.py runserver
pause