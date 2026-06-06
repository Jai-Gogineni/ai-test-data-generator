"""LLM-powered data enrichment for test data generation."""
from dataclasses import dataclass
from typing import Optional

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


@dataclass
class EnrichmentConfig:
    model: str = "gpt-4o-mini"
    temperature: float = 0.7
    max_tokens: int = 500


class LLMEnricher:
    def __init__(self, api_key: Optional[str] = None, config: Optional[EnrichmentConfig] = None):
        self.config = config or EnrichmentConfig()
        self._client = OpenAI(api_key=api_key) if api_key and OpenAI else None

    def enrich_product_description(self, product_name: str, category: str) -> str:
        if not self._client:
            return f"High-quality {category.lower()} product: {product_name}"
        response = self._client.chat.completions.create(
            model=self.config.model,
            messages=[
                {"role": "system", "content": "Generate a brief product description under 50 words."},
                {"role": "user", "content": f"Product: {product_name}, Category: {category}"},
            ],
            temperature=self.config.temperature,
            max_tokens=self.config.max_tokens,
        )
        return response.choices[0].message.content.strip()

    def enrich_review(self, product_name: str, rating: int) -> str:
        if not self._client:
            sentiments = {1: "terrible", 2: "poor", 3: "average", 4: "good", 5: "excellent"}
            return f"This {product_name} is {sentiments.get(rating, 'okay')}."
        response = self._client.chat.completions.create(
            model=self.config.model,
            messages=[{"role": "user", "content": f"Write a {rating}/5 star review for {product_name} in under 30 words."}],
            max_tokens=100,
        )
        return response.choices[0].message.content.strip()
