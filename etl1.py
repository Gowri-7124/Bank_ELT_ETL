from getpass import getpass
import pandas as pd
from sqlalchemy import create_engine

password = getpass("Postgres password: ")
engine = create_engine(f"postgresql+pg8000://postgres:{password}@localhost:5432/bank_db")

for name in ["accounts", "transactions", "loans"]:
    df = pd.read_csv(f"data/{name}.csv", dtype={"account_no": str})   # extract
    df.to_sql(name, engine, schema="raw", if_exists="replace", index=False)   # load
    print(f"Loaded {len(df)} rows into raw.{name}")