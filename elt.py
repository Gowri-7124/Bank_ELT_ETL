from sqlalchemy import text
from db import engine

with engine.begin() as con:
    con.execute(text("DROP TABLE IF EXISTS staging.accounts_elt"))
    con.execute(text("""
        CREATE TABLE staging.accounts_elt AS
        SELECT account_no,
               INITCAP(TRIM(name)) AS name,
               branch_code,
               COALESCE(email, 'not_provided') AS email,
               account_type,
               kyc_done
        FROM raw.accounts
    """))
print("Created staging.accounts_elt")