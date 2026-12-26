import pandas as pd
from db import engine

t = pd.read_sql("SELECT * FROM raw.transactions WHERE txn_status='Success'", engine)
a = pd.read_sql("SELECT account_no, branch_name, region, account_type, kyc_done FROM staging.account_360", engine)

df = t.merge(a, on="account_no")
df["month"] = pd.to_datetime(df["txn_date"]).dt.to_period("M").dt.to_timestamp()
keys = ["month", "region", "branch_name", "account_type", "channel", "txn_type", "kyc_done"]
s = df.groupby(keys, as_index=False).agg(
    txn_count=("txn_id", "count"), total_amount=("amount", "sum"))

s.to_sql("bank_summary", engine, schema="mart", if_exists="replace", index=False)
s.to_csv("data/bank_summary.csv", index=False)
print(f"Loaded {len(s)} rows into mart.bank_summary")