#!/bin/bash
echo "Установка Django проекта..."

# Создание виртуального окружения
python3 -m venv venv

# Активация
source venv/bin/activate

# Установка Django
pip install django

# Настройка БД
python3 manage.py makemigrations
python3 manage.py migrate

echo "Проект установлен! Запустите ./start.sh"