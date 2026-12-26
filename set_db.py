import os
from sqlalchemy import create_engine, text
from getpass import getpass

password = getpass("Postgres password:")
server = f"postgresql+pg8000://postgres:{password}@localhost:5432"

# 1. Create the building (connect to the default "postgres" database first)
engine =create_engine(f"{server}/postgres", isolation_level="AUTOCOMMIT")
with engine.connect() as con:
    if not con.execute(text("SELECT 1 FROM pg_database WHERE datname='bank_db'")).first():
        con.execute(text("CREATE DATABASE bank_db"))

# 2. Go inside it, then create the rooms, the user and the permissions
engine = create_engine(f"{server}/bank_db")
with engine.begin() as con:
    for room in ["raw", "staging", "mart"]:
        con.execute(text(f"CREATE SCHEMA IF NOT EXISTS {room}"))

    if not con.execute(text("SELECT 1 FROM pg_roles WHERE rolname='analyst'")).first():
        con.execute(text("CREATE ROLE analyst LOGIN PASSWORD 'analyst123'"))

    con.execute(text("GRANT CONNECT ON DATABASE bank_db TO analyst"))
    con.execute(text("GRANT USAGE ON SCHEMA mart TO analyst"))
    con.execute(text("ALTER DEFAULT PRIVILEGES IN SCHEMA mart GRANT SELECT ON TABLES TO analyst"))

print("Setup done")