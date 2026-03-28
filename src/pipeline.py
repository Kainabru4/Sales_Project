from src.db import get_engine
from src.load_data import load_dataframe
from src.main import generate_fake_data
from sqlalchemy import text

# Main ETL pipeline: truncate tables, generate fake data, load into PostgreSQL
def run_pipeline():
    print("Starting Data Pipeline...")
    
    engine = get_engine()
    
    # Clear existing data respecting FK dependencies
    with engine.begin() as connection:
        connection.execute(text("TRUNCATE TABLE public.order_items CASCADE"))
        connection.execute(text("TRUNCATE TABLE public.orders CASCADE"))
        connection.execute(text("TRUNCATE TABLE public.products CASCADE"))
        connection.execute(text("TRUNCATE TABLE public.customers CASCADE"))
    
    # Generate fake data
    customers, products, orders, order_items = generate_fake_data()
    
    # Table-to-DataFrame mapping
    tables = {
        "customers": customers, 
        "products": products, 
        "orders": orders, 
        "order_items": order_items
        }
    
    # Load each table
    for table_name, df in tables.items():
        print(f"[INFO] Loading into table: {table_name}")
        load_dataframe(engine, df, table_name)
        print(f"[SUCCESS] Loaded -> {table_name}\n")
        
    print("Pipeline completed successfully.")
    
if __name__ == "__main__":
    run_pipeline()