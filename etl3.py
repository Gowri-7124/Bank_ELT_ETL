import pandas as pd
from db import engine

loans = pd.read_csv("data/loans.csv", dtype={"account_no": str})
accounts = pd.read_sql("SELECT * FROM staging.account_360", engine)

loans = loans.drop_duplicates(subset="loan_id")
risk = loans.merge(accounts, on="account_no", how="left")
risk["high_risk"] = (risk["loan_status"] == "Defaulted") | (risk["kyc_done"] == "No")

risk.to_sql("loan_risk", engine, schema="mart", if_exists="replace", index=False)
print(f"Loaded {len(risk)} rows into mart.loan_risk")