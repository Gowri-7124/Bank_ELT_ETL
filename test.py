from sqlalchemy import text
from db import engine

with engine.connect() as con:
    print(con.execute(text("SELECT current_user")).scalar())