# Module 4: Task Manager App

Простое приложение с интерфейсом командной строки (CLI) для управления задачами, пользователями и категориями. Приложение построено на **Python + SQLAlchemy ORM** и тестируется с помощью **Pytest**. БД: **SQLite**.

## Предметная область: Task Manager
* **Сущности (Таблицы):**
    * `User`: id (PK), username, email (UNIQUE, NOT NULL), tasks (One-to-Many).
    * `Category`: id (PK), name (UNIQUE, NOT NULL), tasks (One-to-Many).
    * `Task`: id (PK), title (NOT NULL), description, status (Enum), user_id (FK), category_id (FK).

---

## Установка и запуск

### 1. Подготовка окружения
Откройте терминал и выполните команды:
```bash
cd module4_app

python3 -m venv venv

# Для Linux/macOS:
source venv/bin/activate
# Для Windows:
venv\Scripts\activate

# Установка зависимостей
pip install -r requirements.txt
```

### 2. Запуск приложения
```bash
python app.py
```
> При первом запуске база данных `app.db` создастся автоматически через вызов `init_db()` (SQLAlchemy Base.metadata.create_all). Интерфейс откроется в виде консольного меню.

---

## Запуск тестов

Тесты написаны с использованием **Pytest** и используют `SQLite in-memory` (`sqlite:///:memory:`) для изолированного тестирования всех сценариев.

Команда для запуска:
```bash
pytest -q tests/test_services.py
```
*Вывод покажет пройденные тесты (минимум 6 проверенных кейсов: CRUD, связи, обработка ошибок).*

### Проверенные сценарии:
1. `test_create_entity` – создание пользователя
2. `test_read_entity` – чтение пользователя по ID
3. `test_update_entity` – изменение статуса задачи
4. `test_delete_entity` – удаление пользователя
5. `test_relation_created` – проверка работы внешних ключей (One-to-Many).
6. `test_error_handling` – проверка обработки 3 ошибок:
    * Удаление несуществующего пользователя.
    * Дублирование `email` в БД (ошибка уникальности).
    * Обновление несуществующей задачи.

---

## Особенности:
* **Управляющая логика:** В `app.py` реализован цикл `while` для консольного меню, условия `if-elif-else` для выбора команд, и `for` для вывода списка в циклах. Обработка пользовательского ввода происходит с помощью `try-except` блоков, предотвращающих падения при `ValueError`.
* **Дополнительно:** Реализован фильтр по статусу во время вывода списка задач.
