"""Tests for data generators."""
import pytest
from src.generators.commerce_data import CommerceDataGenerator
from src.generators.payment_data import PaymentDataGenerator
from src.generators.llm_enricher import LLMEnricher


class TestCommerceData:
    def setup_method(self):
        self.gen = CommerceDataGenerator(seed=42)

    def test_generate_product(self):
        product = self.gen.generate_product()
        assert product.name
        assert product.price > 0
        assert product.category in CommerceDataGenerator.CATEGORIES

    def test_generate_user(self):
        user = self.gen.generate_user()
        assert "@" in user["email"]
        assert user["name"]

    def test_generate_order(self):
        order = self.gen.generate_order()
        assert len(order.products) >= 1
        assert order.total > 0

    def test_generate_batch(self):
        batch = self.gen.generate_batch(count=5)
        assert len(batch["users"]) == 5
        assert len(batch["orders"]) == 5


class TestPaymentData:
    def setup_method(self):
        self.gen = PaymentDataGenerator(seed=42)

    def test_generate_transaction(self):
        txn = self.gen.generate_transaction()
        assert txn.amount > 0
        assert txn.currency in PaymentDataGenerator.CURRENCIES

    def test_generate_refund(self):
        refund = self.gen.generate_refund()
        assert refund.amount > 0
        assert refund.reason in PaymentDataGenerator.REFUND_REASONS


class TestLLMEnricher:
    def test_fallback_without_api_key(self):
        enricher = LLMEnricher()
        desc = enricher.enrich_product_description("Widget", "Electronics")
        assert "electronics" in desc.lower()
