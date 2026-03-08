**Marketplace API**

**Описание проекта**</br>
Бэкенд-решение для маркетплейса, реализованное на высокопроизводительном фреймворке FastAPI. Система включает в себя полноценный цикл управления пользователями, категориями и товарами с разграничением прав доступа.


**Ключевой функционал:**</br>
**Аутентификация и авторизация:** Использование JWT-токенов (OAuth2) и хеширование паролей.

**Управление данными:** Реализована реляционная структура базы данных (Пользователь -> Категория -> Товар).

**Безопасность:** Object-Level Permissions (редактирование и удаление товаров доступно только их владельцам).

**Валидация:** Строгая проверка входящих данных с помощью Pydantic (типизация, ограничения цен и длины строк).

**Оптимизация:** Поддержка асинхронности (Asyncio) на всех этапах работы с базой данных и пагинация выдачи списков.

**Стек технологий**</br>
Language: Python 3.10

Framework: FastAPI

ORM: SQLAlchemy (Async)

Database: SQLite (через aiosqlite)

Migrations: Alembic

Security: Passlib (bcrypt), PyJWT


**Стек технологий**</br>
Language: Python 3.10

Framework: FastAPI

ORM: SQLAlchemy (Async)

Database: SQLite (через aiosqlite)

Migrations: Alembic

Security: Passlib (bcrypt), PyJWT


**Инструкция по запуску**</br>
1. Клонирование репозитория:</br>
git clone <ссылка_на_ваш_репозиторий></br>
cd pet_marketplace
2. Настройка окружения:
Создайте файл .env в корневом каталоге и укажите параметры:</br>
DATABASE_URL=sqlite+aiosqlite:///./marketplace.db </br>
SECRET_KEY=your_secret_key_here </br>
ALGORITHM=HS256
3. Установка зависимостей: </br>
pip install -r requirements.txt
4. Применение миграций:</br>
alembic upgrade head
5. Запуск сервера:</br>
uvicorn app.main:app --reload

Документация API будет доступна по адресу: http://127.0.0.1:8000/docs