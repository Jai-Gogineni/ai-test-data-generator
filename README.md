# AI Test Data Generator

[![CI](https://github.com/Jai-Gogineni/ai-test-data-generator/actions/workflows/ci.yml/badge.svg)](https://github.com/Jai-Gogineni/ai-test-data-generator/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)

AI-powered test data generation framework producing realistic e-commerce, payment, and user data using Faker and LLM enrichment.

## Architecture

```mermaid
graph LR
    subgraph Generators
        CG[Commerce Generator] --> |Products, Users, Orders| DS[Data Store]
        PG[Payment Generator] --> |Transactions, Refunds| DS
    end

    subgraph AI Enrichment
        DS --> LLM[LLM Enricher]
        LLM --> |Descriptions, Reviews| ED[Enriched Data]
    end

    subgraph Validation
        ED --> SV[Schema Validator]
        SV --> |Valid JSON| OUT[Test Output]
    end

    subgraph Outputs
        OUT --> JSON[JSON Files]
        OUT --> API[API Fixtures]
        OUT --> DB[DB Seeds]
    end
```

## Quick Start

```bash
git clone https://github.com/Jai-Gogineni/ai-test-data-generator.git
cd ai-test-data-generator
pip install -r requirements.txt
pytest tests/ -v
```

## Project Structure

```
├── src/
│   ├── generators/
│   │   ├── commerce_data.py      # Orders, products, users
│   │   ├── payment_data.py       # Transactions, refunds
│   │   └── llm_enricher.py       # LLM-powered enrichment
│   └── schemas/
│       └── order_schema.json     # JSON Schema validation
├── tests/
│   └── test_generators.py
├── requirements.txt
└── .github/workflows/ci.yml
```

## Features

- **Commerce Data** — Realistic products, users, and orders via Faker
- **Payment Data** — Transactions with multiple payment methods
- **LLM Enrichment** — AI-generated descriptions and reviews
- **Schema Validation** — JSON Schema enforcement
- **Deterministic Seeds** — Reproducible test data

## License

MIT
