# Business Sales Analytics Pipeline

This project is a small Python ETL pipeline that generates synthetic retail sales data, loads it into PostgreSQL, and provides SQL queries for basic business analysis.

The pipeline creates four related datasets:

- `customers`
- `products`
- `orders`
- `order_items`

It is designed as a simple end-to-end analytics practice project covering data generation, schema validation, database loading, and reporting queries.

## What It Does

The project workflow is:

1. Generate fake business data with `Faker`, `random`, and `pandas`
2. Connect to PostgreSQL with SQLAlchemy
3. Validate DataFrame structure against database tables
4. Truncate existing tables
5. Load fresh data in batches
6. Run analysis queries from the `sql/` directory

## Project Structure

```text
.
|-- src/
|   |-- main.py
|   |-- db.py
|   |-- schema_checks.py
|   |-- load_data.py
|   `-- pipeline.py
|-- sql/
|   |-- create_tables.sql
|   `-- sales_analytics_queries.sql
|-- .env.example
`-- requirements.txt
```

## Main Components

### `src/main.py`

Generates synthetic source data:

- around `300` customers
- `50` products
- `30,000` orders
- order items derived from each order

### `src/db.py`

Builds the PostgreSQL connection using environment variables loaded from `.env`.

### `src/schema_checks.py`

Checks whether target tables exist, aligns DataFrame columns to the table schema, and prevents invalid loads such as empty datasets or oversized batches.

### `src/load_data.py`

Loads pandas DataFrames into PostgreSQL with `to_sql()` using batch inserts.

### `src/pipeline.py`

Runs the full ETL process:

- truncates existing tables
- generates fresh synthetic data
- loads all datasets into PostgreSQL

### `sql/create_tables.sql`

Creates database objects required by the pipeline, including the base tables.

### `sql/sales_analytics_queries.sql`

Contains example analysis queries such as:

- running revenue
- product profit analysis
- order status distribution
- top products by revenue
- customer segmentation
- customer lifetime value
- customers without orders

## Tech Stack

- Python 3.12
- pandas
- Faker
- SQLAlchemy
- psycopg
- python-dotenv
- PostgreSQL

## Setup

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

All required libraries are listed in `requirements.txt`. Install them using:

```powershell
pip install -r requirements.txt
```

This will automatically install packages like pandas, Faker, SQLAlchemy, psycopg, and python-dotenv used by the project.

### 3. Configure environment variables

Create a `.env` file based on `.env.example`.

Example:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sales_project
DB_USER=postgres
DB_PASSWORD=your_password
DB_SCHEMA=public
```

Supported variables:

- `DB_HOST`
- `DB_PORT`
- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_SCHEMA`
- `DB_BATCH_SIZE` optional, defaults to `5000`
- `MAX_LOAD_ROWS` optional, defaults to `100000`

## Database Preparation

Before running the pipeline, create the tables in PostgreSQL by executing:

```sql
\i sql/create_tables.sql
```

Or paste the SQL into your PostgreSQL client such as `psql`, DBeaver, or pgAdmin.

## Running The Pipeline

Run the ETL process with:

```powershell
python -m src.pipeline
```

The pipeline will:

- connect to PostgreSQL
- truncate existing data
- generate a fresh synthetic dataset
- load all tables into the target schema

## Running Analytics Queries

After loading data, run the queries from:

```text
sql/sales_analytics_queries.sql
```

These queries help explore sales performance, profitability, customer value, and order trends.

## Author: Filip Urbaniak
