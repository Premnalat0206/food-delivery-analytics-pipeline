# Food Delivery Analytics Pipeline

## Project Overview

This project is a PySpark-based ETL pipeline built to process and analyze food delivery order data.

The pipeline performs:
- Data ingestion
- Data validation
- Data transformation
- Incremental processing
- Aggregation and analytics
- Parquet output generation

The goal of the project is to simulate a real-world batch data engineering pipeline using modular architecture and scalable processing techniques.

---

## Tech Stack

- Python
- PySpark
- Spark SQL
- Parquet
- Git & GitHub

---

## Project Architecture

food-delivery-analytics-pipeline/
│
├── config/
├── data/
├── logs/
├── output/
├── src/
│   ├── ingestion.py
│   ├── validation.py
│   ├── transformation.py
│   ├── aggregation.py
│   ├── logger.py
│   ├── utils.py
│   └── main.py
│
├── requirements.txt
├── README.md
└── .gitignore

---

## Pipeline Flow

1. Create Spark Session
2. Read raw delivery data
3. Validate records
4. Separate valid and invalid data
5. Apply transformations
    - Incremental filtering
    - Duplicate removal
    - City standardization
6. Generate aggregations
    - City-level revenue
    - Top delivery agents
7. Write parquet outputs
8. Stop Spark session

---

## Features

- Modular ETL architecture
- Incremental data processing
- Logging support
- Config-driven paths
- Reusable utility functions
- Distributed data processing using Spark
- Parquet output support

---

## Aggregations

### City Level Revenue
Calculates total order revenue generated per city.

### Top Delivery Agents
Identifies top delivery agents based on delivery count.

---

## Data Validation Rules

Records are marked invalid when:
- `order_amount <= 0`
- `delivery_time_minutes` is null

Invalid records are stored separately.

---

## How to Run

### Step 1 — Clone Repository

```bash
git clone <repository_url>