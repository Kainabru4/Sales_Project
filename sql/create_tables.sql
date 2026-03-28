CREATE SCHEMA raw;
CREATE SCHEMA analytics;
CREATE SCHEMA marts;

CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
CREATE EXTENSION IF NOT EXISTS citext;
CREATE EXTENSION IF NOT EXISTS btree_gin;

ALTER DATABASE sales_project SET timezone = 'UTC';

CREATE TABLE customers (
customer_id CHAR(4) PRIMARY KEY,
first_name TEXT NOT NULL,
last_name TEXT NOT NULL,
email TEXT,
signup_date DATE,
country TEXT,
income_level TEXT
);

CREATE TABLE products (
product_id INT PRIMARY KEY,
brand TEXT,
product_name TEXT,
unit_price NUMERIC(12,2),
cost NUMERIC (12,2)
);

CREATE TABLE orders (
order_id INT PRIMARY KEY,
customer_id CHAR(4),
order_date DATE,
order_status TEXT
);

CREATE TABLE order_items (
order_item_id INT PRIMARY KEY,
order_id INT,
product_id INT,
quantity INT
);


SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
AND table_type = 'BASE TABLE';

SELECT table_name, column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public'
ORDER BY table_name, ordinal_position;

ALTER TABLE order_items
RENAME COLUMN quantityint TO quantity;
