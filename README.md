# Inventory Management API

Django REST Framework + PostgreSQL bilan qurilgan ombor boshqaruv tizimi.

## Texnologiyalar

- Python 3.11
- Django 5.2
- Django REST Framework
- PostgreSQL
- Docker & Docker Compose
- django-filter (filter, search, ordering)
- Faker (test ma'lumot)

## Ishga tushirish

### Docker orqali

```bash
git clone https://github.com/Zikrillo001/inventory-api.git
cd inventory-api
docker-compose up --build
```

### Local

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 100k test ma'lumot yuklash

```bash
python manage.py seed_data
```

## API Endpointlar

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET/POST | /api/categories/ | Kategoriyalar |
| GET/POST | /api/products/ | Mahsulotlar |
| GET/POST | /api/warehouses/ | Omborlar |
| GET/POST | /api/orders/ | Buyurtmalar |
| GET/PUT/DELETE | /api/products/{id}/ | Bitta mahsulot |
| GET/PUT/DELETE | /api/orders/{id}/ | Bitta buyurtma |

## Filter imkoniyatlari

/api/products/?search=laptop
/api/products/?category=1
/api/products/?ordering=-price
/api/products/?low_stock=true
/api/orders/?status=pending
/api/orders/?warehouse=1

## Browsable API

http://localhost:8000/api/
