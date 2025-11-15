@echo off
echo Установка Django проекта...

:: Создание виртуального окружения
python -m venv venv

:: Активация виртуального окружения
call venv\Scripts\activate.bat

:: Установка Django
pip install django

:: Настройка БД
python manage.py makemigrations
python manage.py migrate

echo Проект установлен! Запустите start.bat
pause