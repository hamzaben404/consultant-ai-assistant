import os
import psycopg2
from sqlalchemy import create_engine
import duckdb

def get_postgres_connection():
    """Connect to PostgreSQL for metadata storage."""
    host = os.getenv("POSTGRES_HOST", "localhost")
    user = os.getenv("POSTGRES_USER", "consultant")
    password = os.getenv("POSTGRES_PASSWORD", "consultant_secure_password")
    db = os.getenv("POSTGRES_DB", "consultant_ai")
    port = os.getenv("POSTGRES_PORT", "5432")
    
    conn_string = f"postgresql://{user}:{password}@{host}:{port}/{db}"
    return create_engine(conn_string)

def get_duckdb_connection():
    """Connect to DuckDB for analytical processing."""
    db_path = "data/processed/consultant.duckdb"
    return duckdb.connect(db_path)

def get_chromadb_client():
    """Connect to ChromaDB for embeddings."""
    import chromadb
    host = os.getenv("CHROMADB_HOST", "localhost")
    port = int(os.getenv("CHROMADB_PORT", "8000"))
    
    return chromadb.HttpClient(host=host, port=port)