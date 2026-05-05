# Контрольная работа №3 по FastAPI

Репозиторий содержит решения заданий из КР-3 с поэтапным развитием проекта.

## Содержание

1. [Что внутри репозитория](#что-внутри-репозитория)
2. [Как скачать проект](#как-скачать-проект)
3. [Настройка окружения](#настройка-окружения)
4. [Переменные окружения (.env)](#переменные-окружения-env)
5. [Как запускать задания](#как-запускать-задания)
6. [Как тестировать каждое задание](#как-тестировать-каждое-задание)

## Что внутри репозитория

- `6.1` - базовая HTTP Basic аутентификация для `GET /login`
- `6.2` - регистрация + хеширование паролей (`passlib`) + Basic login
- `6.3` - управление документацией по `MODE` (`DEV`/`PROD`) + защита `/docs`
- `6.4` - JWT-аутентификация (`/login`, `/protected_resource`)
- `6.5` - JWT + регистрация + rate limit (`slowapi`)
- `7.1` - RBAC: роли `admin/user/guest` и ролевые эндпоинты
- `8.1` - SQLite: таблица `users` и регистрация (raw SQL)
- `8.2` - SQLite CRUD для `Todo` + регистрация пользователя

Во всех ключевых заданиях код разнесен по слоям:

- `main.py` - только API-роуты и инициализация
- `schemas.py` - Pydantic-модели
- `services.py` - бизнес-логика
- `repositories.py` - доступ к данным
- `security.py`/`settings.py` - безопасность и конфигурация (где необходимо)

## Как скачать проект

### Вариант 1: через git clone

```bash
git clone https://github.com/Rithmer/fapi-kr3.git
cd fapi-kr3
```

### Вариант 2: скачать ZIP

1. Откройте страницу репозитория на GitHub.
2. Нажмите `Code` -> `Download ZIP`.
3. Распакуйте архив и откройте папку проекта в VS Code.

## Настройка окружения

Из корня проекта:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Проверка, что зависимости установлены:

```bash
pip list
```

## Переменные окружения (.env)

Скопируйте шаблон:

```bash
cp .env.example .env
```

Откройте `.env` и замените значения на свои. Пример:

```env
MODE=DEV
DOCS_USER=my_docs_user
DOCS_PASSWORD=my_docs_password
JWT_SECRET_KEY=my_super_secret_key_please_change
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=30
```

Описание переменных:

- `MODE` - режим для задания `6.3` (`DEV` или `PROD`)
- `DOCS_USER`, `DOCS_PASSWORD` - логин/пароль для доступа к `/docs` в `DEV`
- `JWT_SECRET_KEY` - секрет подписи JWT (используется в `6.5` и `7.1`)
- `JWT_ALGORITHM` - алгоритм JWT
- `JWT_EXPIRE_MINUTES` - время жизни токена

## Как запускать задания

Папки называются `6.1`, `6.2` и т.д., поэтому запуск делается через `--app-dir`.

Общий формат:

```bash
uvicorn main:app --app-dir <папка_задания> --reload
```

Примеры:

```bash
uvicorn main:app --app-dir 6.1 --reload
uvicorn main:app --app-dir 6.2 --reload
uvicorn main:app --app-dir 6.3 --reload
uvicorn main:app --app-dir 6.4 --reload
uvicorn main:app --app-dir 6.5 --reload
uvicorn main:app --app-dir 7.1 --reload
uvicorn main:app --app-dir 8.1 --reload
uvicorn main:app --app-dir 8.2 --reload
```

Для задания `8.1` один раз создайте таблицу перед запуском API:

```bash
python3 8.1/init_db.py
```

## Как тестировать каждое задание

Ниже готовые `curl`-сценарии.
Перед тестом убедитесь, что запущено нужное приложение на `http://127.0.0.1:8000`.

### 6.1 - Basic Auth

Запуск:

```bash
uvicorn main:app --app-dir 6.1 --reload
```

Проверка:

```bash
# успешный вход
curl -i -u admin:qwerty http://127.0.0.1:8000/login

# неверный пароль -> 401
curl -i -u admin:wrong http://127.0.0.1:8000/login
```

### 6.2 - Register + хеширование + Basic login

Запуск:

```bash
uvicorn main:app --app-dir 6.2 --reload
```

Проверка:

```bash
# регистрация
curl -i -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"user1","password":"correctpass"}'

# успешный логин
curl -i -u user1:correctpass http://127.0.0.1:8000/login

# неверный пароль -> 401
curl -i -u user1:wrongpass http://127.0.0.1:8000/login
```

### 6.3 - DEV/PROD + защита docs

Запуск (DEV):

```bash
MODE=DEV uvicorn main:app --app-dir 6.3 --reload
```

Проверка (DEV) - сначала неверный доступ, потом верный:

```bash
# 1) без credentials -> 401
curl -i http://127.0.0.1:8000/docs

# 2) неверные credentials -> 401
curl -i -u wrong:wrong http://127.0.0.1:8000/docs

# 3) верные credentials из .env -> 200
curl -i -u admin:admin http://127.0.0.1:8000/docs

# 4) openapi.json ведет себя так же:
curl -i -u admin:admin http://127.0.0.1:8000/openapi.json
```

Запуск (PROD):

```bash
MODE=PROD uvicorn main:app --app-dir 6.3 --reload
```

Проверка (PROD):

```bash
# документация недоступна -> 404
curl -i http://127.0.0.1:8000/docs
curl -i http://127.0.0.1:8000/openapi.json
```

### 6.4 - JWT (базовая версия)

Запуск:

```bash
uvicorn main:app --app-dir 6.4 --reload
```

Проверка:

```bash
# получить токен
curl -i -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username":"john_doe","password":"securepassword123"}'

# использовать токен
curl -i http://127.0.0.1:8000/protected_resource \
  -H "Authorization: Bearer <TOKEN>"
```

### 6.5 - JWT + register + rate limit

Запуск:

```bash
uvicorn main:app --app-dir 6.5 --reload
```

Проверка:

```bash
# регистрация (лимит: 1 запрос/минута)
curl -i -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"qwerty123"}'

# логин (лимит: 5 запросов/минута)
curl -i -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username":"alice","password":"qwerty123"}'

# доступ к защищенному ресурсу
curl -i http://127.0.0.1:8000/protected_resource \
  -H "Authorization: Bearer <TOKEN>"
```

### 7.1 - RBAC (admin/user/guest)

Запуск:

```bash
uvicorn main:app --app-dir 7.1 --reload
```

Проверка:

```bash
# зарегистрировать admin
curl -i -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"root","password":"rootpass","role":"admin"}'

# логин
curl -i -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username":"root","password":"rootpass"}'

# admin endpoint
curl -i -X POST http://127.0.0.1:8000/admin/resource \
  -H "Authorization: Bearer <TOKEN>"

# endpoint для admin/user
curl -i http://127.0.0.1:8000/user/resource \
  -H "Authorization: Bearer <TOKEN>"

# endpoint для всех ролей
curl -i http://127.0.0.1:8000/guest/resource \
  -H "Authorization: Bearer <TOKEN>"
```

### 8.1 - SQLite users register

Подготовка БД:

```bash
python3 8.1/init_db.py
```

Запуск:

```bash
uvicorn main:app --app-dir 8.1 --reload
```

Проверка:

```bash
curl -i -X POST http://127.0.0.1:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test_user","password":"12345"}'
```

### 8.2 - SQLite Todo CRUD

Запуск:

```bash
uvicorn main:app --app-dir 8.2 --reload
```

Проверка:

```bash
# создать todo
curl -i -X POST http://127.0.0.1:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'

# получить todo
curl -i http://127.0.0.1:8000/todos/1

# обновить todo
curl -i -X PUT http://127.0.0.1:8000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"title":"Buy groceries","description":"Milk, eggs, bread","completed":true}'

# удалить todo
curl -i -X DELETE http://127.0.0.1:8000/todos/1
```
