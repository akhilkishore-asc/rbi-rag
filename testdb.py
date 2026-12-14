import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    row = conn.execute(
        "select extversion from pg_extension where extname = 'vector'"
    ).fetchone()
    print("Connected. pgvector version:", row[0]) 