from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker
from inventory.models import Category, Product, Warehouse, Order
from decimal import Decimal
import random

fake = Faker()

CATEGORIES = [
    "Electronics", "Clothing", "Food", "Furniture",
    "Sports", "Books", "Toys", "Tools", "Medicine", "Cosmetics"
]

WAREHOUSES = [
    ("Toshkent ombori", "Toshkent, Chilonzor"),
    ("Samarqand ombori", "Samarqand, Registon"),
    ("Namangan ombori", "Namangan, Uychi"),
    ("Buxoro ombori", "Buxoro, Ark"),
    ("Andijon ombori", "Andijon, Asaka"),
]

class Command(BaseCommand):
    help = "100k test ma'lumot yaratadi"

    def handle(self, *args, **kwargs):
        self.stdout.write("Ma'lumotlar tozalanmoqda...")
        Order.objects.all().delete()
        Product.objects.all().delete()
        Category.objects.all().delete()
        Warehouse.objects.all().delete()

        self.stdout.write("Kategoriyalar yaratilmoqda...")
        categories = []
        for name in CATEGORIES:
            cat, _ = Category.objects.get_or_create(name=name, defaults={"description": fake.sentence()})
            categories.append(cat)

        self.stdout.write("Omborlar yaratilmoqda...")
        warehouses = []
        for name, location in WAREHOUSES:
            wh, _ = Warehouse.objects.get_or_create(name=name, defaults={"location": location})
            warehouses.append(wh)

        self.stdout.write("100k mahsulot yaratilmoqda...")
        products = []
        batch = []
        for i in range(100_000):
            batch.append(Product(
                name=fake.catch_phrase(),
                sku=f"SKU-{i+1:07d}",
                category=random.choice(categories),
                price=Decimal(str(round(random.uniform(1, 10000), 2))),
                quantity=random.randint(0, 1000),
                min_quantity=random.randint(5, 50),
            ))
            if len(batch) == 5000:
                Product.objects.bulk_create(batch)
                products.extend(batch)
                batch = []
                self.stdout.write(f"  {i+1} ta yaratildi...")

        self.stdout.write("20k buyurtma yaratilmoqda...")
        all_products = list(Product.objects.all())
        order_batch = []
        for i in range(20_000):
            product = random.choice(all_products)
            qty = random.randint(1, 10)
            order_batch.append(Order(
                order_number=f"ORD-{i+1:07d}",
                product=product,
                warehouse=random.choice(warehouses),
                quantity=qty,
                total_price=product.price * qty,
                status=random.choice(["pending", "confirmed", "shipped", "delivered", "cancelled"]),
            ))
            if len(order_batch) == 2000:
                Order.objects.bulk_create(order_batch)
                order_batch = []

        self.stdout.write(self.style.SUCCESS("Tayyor! 100k mahsulot + 20k buyurtma yaratildi."))