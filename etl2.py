from getpass import getpass
import pandas as pd
from sqlalchemy import create_engine

password = getpass("Postgres password: ")
engine = create_engine(f"postgresql+pg8000://postgres:{password}@localhost:5432/bank_db")

# EXTRACT
a = pd.read_sql("SELECT * FROM raw.accounts", engine)
t = pd.read_sql("SELECT * FROM raw.transactions", engine)

# CHECK
for label, df, key in [("accounts", a, "account_no"), ("transactions", t, "txn_id")]:
    print(f"\n--- {label}: {len(df)} rows ---")
    print("Nulls:\n", df.isnull().sum())
    print("Duplicate rows:", df.duplicated().sum())
    print("Duplicate keys:", df[key].duplicated().sum())

# TRANSFORM
a = a.drop_duplicates(subset="account_no").dropna(subset=["account_no"])
t = t.drop_duplicates(subset="txn_id").dropna(subset=["txn_id", "account_no", "amount"])

a["name"] = a["name"].str.strip().str.title()
proper = a.groupby("branch_code")["branch_name"].agg(lambda s: s.mode()[0])
a["branch_name"] = a["branch_code"].map(proper)
a["email"] = a["email"].fillna("not_provided")
for col in ["date_of_birth", "account_opened_on"]:
    a[col] = pd.to_datetime(a[col], errors="coerce")

t = t[(t["txn_status"] == "Success") & (t["amount"] > 0)]

totals = t.groupby("account_no", as_index=False).agg(
    txn_count=("txn_id", "count"), txn_amount=("amount", "sum"))
out = a.merge(totals, on="account_no", how="left").fillna({"txn_count": 0, "txn_amount": 0})

# LOAD
out.to_sql("account_360", engine, schema="staging", if_exists="replace", index=False)
print(f"\nLoaded {len(out)} rows into staging.account_360")