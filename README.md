# django_practice

Учебный Django-проект по лекции №07
«Введение в Django».

## О проекте

Проект создан для изучения основ Django.

В проекте реализованы:
- создание Django-проекта;
- настройка маршрутизации;
- обработчик HTTP-запроса;
- вывод страницы Hello World.


## Используемые технологии

- Python
- Django
- HTML
- Git

## Установка и запуск

Распакуй архив (или скачай проект с GitHub), открой папку `django_practice` в PyCharm. В терминале PowerShell из этой папки по очереди выполни команды:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 8001
```

Открой в браузере: http://127.0.0.1:8001/

Файл `manage.py` находится в корне проекта. Переходить в другие папки не нужно. Если сервер уже запущен, останови его сочетанием Ctrl+C. При повторном запуске достаточно последней команды.

На главной странице появится надпись Hello World!

## Автор
Моторыгин Павел
