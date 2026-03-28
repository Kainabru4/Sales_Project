import os
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from dotenv import load_dotenv

load_dotenv(encoding="utf-8") # Load environment variables from .env file

def get_engine():
    # Required DV credentials
    required = ["DB_USER", "DB_PASSWORD", "DB_HOST", "DB_PORT", "DB_NAME"]
    # Check for missing variables
    missing = [k for k in required if not os.getenv(k)]
    if missing:
        raise RuntimeError(f"Missing env vars: {missing}")

    # Read and clean environment variables
    user = os.getenv("DB_USER").strip()
    password = os.getenv("DB_PASSWORD").strip()
    host = os.getenv("DB_HOST").strip()
    port = int(os.getenv("DB_PORT").strip())
    db = os.getenv("DB_NAME").strip()

    print("DEBUG VALUES:")
    print(repr(user))
    print(repr(password))
    print(repr(host))
    print(repr(port))
    print(repr(db))
    
    # Build PostgreSQL connection URL
    url = URL.create(
        drivername="postgresql+psycopg",
        username=user,
        password=password,
        host=host,
        port=port,
        database=db,
    )
    
    # Create SQLAlchemy engine with connection pooling
    return create_engine(
        url,
        pool_pre_ping=True, # checks connection before using it
        future=True
    )

if __name__ == "__main__":
    get_engine()