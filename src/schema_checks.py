import os
import pandas as pd
from sqlalchemy import inspect

# Maximum allowed rows for loading
MAX_ROWS = int(os.getenv("MAX_LOAD_ROWS", 100_000))

def get_table_columns(engine, table_name, schema="public"):
    
    inspector = inspect(engine)
    
    if not inspector.has_table(table_name, schema=schema):
        raise ValueError(f"Table {schema}.{table_name} does not exist")
    
    columns = inspector.get_columns(table_name, schema=schema)
    
    # Return column metadata as dictionary
    return {col["name"]: col for col in columns}

# Align DataFrame structure with database schema
def align_df_to_table(df: pd.DataFrame, table_columns: dict):
    
    db_columns = list(table_columns.keys())
    df_columns = df.columns.tolist()
    
    missing = set(db_columns) - set(df_columns)
    extra = set(df_columns) - set(db_columns)
    
    # Remove columns not present in DB
    if extra:
        print(f" [INFO] Dropping extra columns not in DB: {extra}")
        df = df.drop(columns=list(extra))
        
    missing_required = []
    
    for col in missing:
        col_meta = table_columns[col]
        
        # Add nullable columns or track required ones
        if not col_meta.get("nullable", True):
            missing_required.append(col)
        else:
            df[col] = None
    
    if missing_required:
        raise ValueError(f"Missing required columns in DataFrame: {missing_required}")
    
    # Reorder columns to match DB schema
    df = df[db_columns]
    
    # Basic type validation
    for col, meta in table_columns.items():
        expected_type = meta.get("type")
        if expected_type is not None:
            df_type = df[col].dtype
            if pd.api.types.is_numeric_dtype(df[col]) and "INTEGER" not in str(expected_type):
                print(f"[WARNING] Column {col} type mismatch: DataFrame={df_type}, DB={expected_type}")
    
    return df

# Ensure DataFrame is safe for loading
def verify_row_count(df: pd.DataFrame):
    
    n = len(df)
    
    if n == 0:
        raise ValueError("DataFrame is empty.")
    if n > MAX_ROWS:
        raise ValueError("DataFrame exceeds row limit.")