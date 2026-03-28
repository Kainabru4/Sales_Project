import os
from src.schema_checks import get_table_columns, align_df_to_table, verify_row_count

SCHEMA = os.getenv("DB_SCHEMA", "public")
BATCH_SIZE = int(os.getenv("DB_BATCH_SIZE", 5000))

# Load DataFrame into PostgreSQL using batching and schema validation
def load_dataframe(engine, df, table_name):
    verify_row_count(df)
    
    # Fetch DB schema and align DataFrame
    table_columns = get_table_columns(engine, table_name, SCHEMA)
    df_aligned = align_df_to_table(df, table_columns)
    
    total_rows = len(df_aligned)
    
    print(f"Loading {len(df_aligned)} rows into {SCHEMA}.{table_name}")
    print(f"Columns: {list(df_aligned.columns)}")
    print(f"Batch size: {BATCH_SIZE}")
    
    # Start transaction
    with engine.begin() as connection:
        
        # Insert data in batches
        for start in range(0, total_rows, BATCH_SIZE):
            end = start + BATCH_SIZE
            batch_df = df_aligned.iloc[start:end]
            
            print(f"Loading batch {start} - {min(end, total_rows)}")
            
            batch_df.to_sql(
                name = table_name,
                con = connection,
                schema = SCHEMA,
                if_exists = "append",
                index = False,
                method = "multi" # multi-row insert
        )
    
    print("Loading completed.")