# Модуль поиска и фильтрации по каталогу учебных материалов
Веб-приложение на Django для поиска и фильтрации учебных материалов.
Реализована фасетная фильтрация, многоуровневая сортировка, пагинация, кэширование запросов в БД, REST API с курсорной пагинацией и система авторизации.

[![CI](https://github.com/DomiVivi/Search-and-filtering-module/actions/workflows/ci.yml/badge.svg)](https://github.com/DomiVivi/Search-and-filtering-module/actions)
![Coverage]()

## Архитектура
Проект разделен на логические модули:
* `src/catalog/` — основное приложение.
* `src/config/` — настройки Django-проекта.
* `src/static/` — статические файлы.
* `src/templates/` — HTML-шаблоны.
* `tests/` — unit-тесты.
* `.github/workflows/ci.yml` — конвейер CI для автопроверки кода и покрытия.

## Инструкция по запуску
1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/DomiVivi/Search-and-filtering-module.git
2. Создайте и активируйте виртуальное окружение:
    ```bash
    python -m venv venv
    source venv/Scripts/activate
3. Установите зависимости:
    ```bash
    pip install -r requirements.txt
4. Настройте подключение к SQL Server в src/config/settings.py (блок DATABASES)
Пример:
    ```python
       DATABASES = {
        "default": {
            "ENGINE": "mssql",
            "NAME": "Название бд",
            "HOST": "Хост",
            "PORT": "",
            "OPTIONS": {
                "driver": "ODBC Driver 18 for SQL Server",
                "extra_params": "TrustServerCertificate=yes; Trusted_Connection=yes;",
            },
        }
    }
5. Примените миграции:
    ```bash
    cd src
    python manage.py migrate
6. Создайте администратора:
    ```bash 
    python manage.py createsuperuser
7. Запустите сервер:
    ```bash 
    python manage.py runserver


## Примеры использования API
**Запрос списка материалов (JSON):**
`GET /api/materials/`
*Пример ответа:*
```json
{
    "next": null,
    "previous": "http://127.0.0.1:8000/api/materials/?cursor=cj0xJnA9MjAyNi0xMS0xMSsyMCUzQTIyJTNBMTcuMDY4MTY1JTJCMDAlM0EwMA%3D%3D",
    "results": [
        {
            "id": 1,
            "name": "Работа с базами данных на языке Python с использованием библиотеки SQLAlchemy 2.0",
            "description": "Представляет собой руководство по использованию библиотеки SQLAlchemy \r\n2.0, охватывающее основные концепции и практические примеры для эффективно\r\nго управления базами данных в приложениях на Python.",
            "link": "https://tstu.ru/book/elib1/pdf/2024/EliseevAI2.pdf?ysclid=mwck06pjel268158237",
            "author_name": "А. И. Елисеев",
            "discipline_name": "Информатика",
            "type_name": "Учебное пособие",
            "language_name": "Русский",
            "year_value": 2024
        }
    ]
}
