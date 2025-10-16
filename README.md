# Electronics Network (Django + DRF)

Тестовый проект: иерархическая сеть по продаже электроники с админ-панелью и API.

## Требования
- Python 3.8+
- Django 3+
- DRF 3.10+
- PostgreSQL 10+ (поддерживается через переменные окружения)
- (Опционально) SQLite для локального быстрого старта

## Установка и запуск локально (SQLite)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Админ-панель: `http://127.0.0.1:8000/admin/`

API:
- `GET/POST /api/nodes/`
- `GET/PUT/PATCH/DELETE /api/nodes/{id}/`
- Фильтрация по стране: `/api/nodes/?country=Russia`
- `GET/POST /api/products/`
- `GET/PUT/PATCH/DELETE /api/products/{id}/`

Доступ к API только для активных сотрудников (`is_active=True` и `is_staff=True`).
Войти можно через basic/session auth (DRF).

## PostgreSQL через переменные окружения
Настройте переменные окружения, чтобы использовать Postgres (иначе будет SQLite):
- `POSTGRES_HOST`
- `POSTGRES_PORT` (по умолчанию 5432)
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`

## Бизнес-логика / Проверки
- Иерархия из трёх уровней задаётся через связь `supplier` (self FK). Уровень вычисляется как длина цепочки до корня (0 — завод).
- Каждое звено имеет:
  - название, контакты (email/страна/город/улица/дом),
  - продукты (M2M к `Product`),
  - поставщика (FK на предыдущее звено),
  - задолженность `Decimal(12,2)`,
  - `created_at` (auto).
- Админ-панель:
  - ссылка на поставщика внутри страницы объекта,
  - фильтр по городу,
  - admin action «Очистить задолженность».
- API:
  - CRUD для `NetworkNode` (поставщик задаётся через поле `supplier`),
  - обновление поля `debt_to_supplier` через API запрещено (на create можно задать, на update игнорируется),
  - фильтрация по стране `?country=...`,
  - доступ только активным сотрудникам.

## Примеры запросов
```bash
# Создать продукт
curl -u admin:pass -X POST http://127.0.0.1:8000/api/products/ -H "Content-Type: application/json" -d '{"name":"Smartphone","model":"X100","release_date":"2024-09-01"}'

# Создать завод (уровень 0)
curl -u admin:pass -X POST http://127.0.0.1:8000/api/nodes/ -H "Content-Type: application/json" -d '{
  "type":"factory","name":"Завод 1","email":"f1@example.com","country":"Russia","city":"Уфа","street":"Центральная","house_number":"1","debt_to_supplier":"0.00"
}'

# Создать розничную сеть с поставщиком-заводом (уровень 1)
curl -u admin:pass -X POST http://127.0.0.1:8000/api/nodes/ -H "Content-Type: application/json" -d '{
  "type":"retail","name":"Ритейл 1","email":"r1@example.com","country":"Russia","city":"Москва","street":"Ленина","house_number":"10","supplier":1,"debt_to_supplier":"120000.50"
}'

# Попытка обновить задолженность (будет проигнорирована)
curl -u admin:pass -X PATCH http://127.0.0.1:8000/api/nodes/2/ -H "Content-Type: application/json" -d '{"debt_to_supplier":"0.00"}'
```

## Примечания
- Для наглядности поле `level` вычисляется на лету и доступно в API как read-only.
- В админке включён автокомплит по `supplier` и `products`.
