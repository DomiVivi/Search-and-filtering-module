# Модуль поиска и фильтрации по каталогу учебных материалов
Веб-приложение на Django для поиска и фильтрации учебных материалов.
Реализована фасетная фильтрация, многоуровневая сортировка, пагинация, кэширование запросов в БД, REST API с курсорной пагинацией и система авторизации.

[![CI](https://github.com/DomiVivi/Search-and-filtering-module/actions/workflows/ci.yml/badge.svg)](https://github.com/DomiVivi/Search-and-filtering-module/actions)
![Coverage](https://img.shields.io/badge/coverage-90%25-green)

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
   ```
2. Создайте и активируйте виртуальное окружение:
    ```bash
    python -m venv venv
    source venv/Scripts/activate
    ```
3. Установите зависимости:
    ```bash
    pip install -r requirements.txt
    ```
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
    ```
5. Примените миграции:
    ```bash
    cd src
    python manage.py migrate
    ```
6. Создайте администратора:
    ```bash 
    python manage.py createsuperuser
    ```
7. Запустите сервер:
    ```bash 
    python manage.py runserver
    ```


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
```
## Скриншоты
Админ-панель
<img width="1884" height="913" alt="image" src="https://github.com/user-attachments/assets/f4bbdc80-18ec-447f-8d14-861b5aaaf93f" />
Главная страница для админа
<img width="1495" height="852" alt="image" src="https://github.com/user-attachments/assets/1793ba7b-ada0-4696-a711-47ed0f956c46" />
Главная страница до входа
<img width="1505" height="854" alt="image" src="https://github.com/user-attachments/assets/08e954e2-3554-45f0-8fbe-ee9975d21027" />
Регистрация
<img width="1519" height="771" alt="image" src="https://github.com/user-attachments/assets/1859be4e-5b85-45fc-86ab-3742c67c536c" />
Вход
<img width="1451" height="779" alt="image" src="https://github.com/user-attachments/assets/7193ac02-ad2a-4598-ab7d-2e4584f8a442" />
Главная страница для пользователя
<img width="1444" height="845" alt="image" src="https://github.com/user-attachments/assets/3627de95-ada2-482d-9368-7611e90fbf9c" />
REST API с курсорной пагинацией
<img width="1523" height="873" alt="image" src="https://github.com/user-attachments/assets/2357802b-8a92-403b-9b0d-bd0772961473" />






