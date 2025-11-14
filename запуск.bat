@echo off
chcp 65001
echo =================================
echo    ПРОГРАММА УЧЕТА ПОСТАВОК
echo =================================

echo 1. Проверка виртуального окружения...
if exist "venv\Scripts\python.exe" (
    echo    Используется виртуальное окружение
    set PYTHON_CMD=venv\Scripts\python.exe
) else (
    echo    Используется системный Python
    set PYTHON_CMD=python
)

echo 2. Проверка установки Django...
%PYTHON_CMD% -c "import django" >nul 2>&1
if errorlevel 1 (
    echo    Установка Django...
    pip install django
)

echo 3. Настройка базы данных...
%PYTHON_CMD% manage.py migrate

echo 4. Запуск программы...
echo    Открываю браузер...
start http://127.0.0.1:8000

echo =================================
echo    СЕРВЕР ЗАПУЩЕН!
echo    Адрес: http://127.0.0.1:8000
echo    Для остановки закройте это окно
echo =================================

%PYTHON_CMD% manage.py runserver

pause