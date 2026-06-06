"""Generate realistic e-commerce test data."""
import random
import uuid
from dataclasses import dataclass, field
from typing import Optional
from faker import Faker

fake = Faker()


@dataclass
class Product:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    name: str = ""
    category: str = ""
    price: float = 0.0
    sku: str = ""


@dataclass
class Order:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str = ""
    products: list = field(default_factory=list)
    total: float = 0.0
    status: str = "pending"


class CommerceDataGenerator:
    CATEGORIES = ["Electronics", "Clothing", "Home & Garden", "Sports", "Books"]
    STATUSES = ["pending", "confirmed", "shipped", "delivered", "cancelled"]

    def __init__(self, seed: Optional[int] = None):
        if seed:
            Faker.seed(seed)
            random.seed(seed)

    def generate_product(self) -> Product:
        return Product(
            name=fake.catch_phrase(),
            category=random.choice(self.CATEGORIES),
            price=round(random.uniform(9.99, 999.99), 2),
            sku=f"SKU-{fake.bothify('??-####').upper()}",
        )

    def generate_user(self) -> dict:
        return {
            "id": str(uuid.uuid4()),
            "email": fake.email(),
            "name": fake.name(),
            "address": {"street": fake.street_address(), "city": fake.city(), "state": fake.state_abbr(), "zip": fake.zipcode()},
        }

    def generate_order(self, user_id: Optional[str] = None) -> Order:
        products = [self.generate_product() for _ in range(random.randint(1, 5))]
        return Order(
            user_id=user_id or str(uuid.uuid4()),
            products=[{"id": p.id, "name": p.name, "price": p.price} for p in products],
            total=round(sum(p.price for p in products), 2),
            status=random.choice(self.STATUSES),
        )

    def generate_batch(self, count: int = 10) -> dict:
        users = [self.generate_user() for _ in range(count)]
        orders = [self.generate_order(user_id=u["id"]) for u in users]
        return {"users": users, "orders": orders}
