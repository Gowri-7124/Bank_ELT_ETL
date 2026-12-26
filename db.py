from sqlalchemy import create_engine, URL

url = URL.create(
    "postgresql+pg8000",
    username="postgres",
    password="your_password_here",   # same as in Power BI
    host="127.0.0.1",
    port=5432,
    database="bank_db",
)
engine = create_engine(url)