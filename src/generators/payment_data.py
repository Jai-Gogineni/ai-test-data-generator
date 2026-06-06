"""Generate realistic payment and transaction test data."""
import random
import uuid
from dataclasses import dataclass, field
from typing import Optional
from faker import Faker

fake = Faker()


@dataclass
class Transaction:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    order_id: str = ""
    amount: float = 0.0
    currency: str = "USD"
    method: str = "credit_card"
    status: str = "completed"


@dataclass
class Refund:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    transaction_id: str = ""
    amount: float = 0.0
    reason: str = ""
    status: str = "pending"


class PaymentDataGenerator:
    METHODS = ["credit_card", "debit_card", "paypal", "apple_pay", "bank_transfer"]
    CURRENCIES = ["USD", "EUR", "GBP", "CAD"]
    REFUND_REASONS = ["defective", "wrong_item", "not_as_described", "changed_mind"]

    def __init__(self, seed: Optional[int] = None):
        if seed:
            Faker.seed(seed)
            random.seed(seed)

    def generate_transaction(self, order_id: Optional[str] = None) -> Transaction:
        return Transaction(
            order_id=order_id or str(uuid.uuid4()),
            amount=round(random.uniform(10.0, 5000.0), 2),
            currency=random.choice(self.CURRENCIES),
            method=random.choice(self.METHODS),
        )

    def generate_refund(self, transaction_id: Optional[str] = None) -> Refund:
        return Refund(
            transaction_id=transaction_id or str(uuid.uuid4()),
            amount=round(random.uniform(5.0, 500.0), 2),
            reason=random.choice(self.REFUND_REASONS),
            status=random.choice(["pending", "approved", "processed"]),
        )
