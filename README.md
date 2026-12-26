# Bank ETL and ELT Project

This project demonstrates both ETL and ELT-style workflows using PostgreSQL and Python. It includes synthetic bank data, Python scripts that load and transform the data, a PostgreSQL mart for reporting, and a Power BI dashboard (`dashboard.pbix`).

## Project contents

- `data/accounts.csv`, `data/transactions.csv`, `data/loans.csv` - source bank data.
- `data/bank_summary.csv` - generated reporting summary.
- `raw_bank.py` - generates the synthetic CSV source files.
- `set_db.py` - creates the `bank_db` database, schemas, and analyst role.
- `etl1.py` - loads source CSV files into `raw`.
- `etl2.py` - cleans and joins account and transaction data into `staging.account_360`.
- `etl3.py` - creates the loan-risk mart in `mart.loan_risk`.
- `summary.py` - creates `mart.bank_summary` and exports `data/bank_summary.csv`.
- `elt.py` - ELT-style SQL example that creates `staging.accounts_elt` from `raw.accounts`.
- `db.py` - shared SQLAlchemy PostgreSQL connection.
- `test.py` - checks the database connection and prints the current PostgreSQL user.
- `dashboard.pbix` - Power BI report.

## Requirements

- Python 3
- PostgreSQL running locally on port `5432`
- Python packages:

  ```powershell
  pip install pandas sqlalchemy pg8000
  ```

- Power BI Desktop (optional, for viewing or refreshing `dashboard.pbix`)

## Database setup

1. Start PostgreSQL and ensure the `postgres` login is available.
2. Update the password placeholder in `db.py`:

   ```python
   password="your_password_here"
   ```

   Use the same PostgreSQL password in scripts that prompt for it.
3. From the project directory, run:

   ```powershell
   python set_db.py
   ```

   Enter the `postgres` password when prompted. This creates `bank_db`, the `raw`, `staging`, and `mart` schemas, and the `analyst` role.

## Run the ETL pipeline

Run from the project root:

```powershell
python etl1.py
python etl2.py
python etl3.py
python summary.py
```

`etl1.py` and `etl2.py` prompt for the PostgreSQL password. The remaining scripts use the shared `db.py` connection, so the password must be configured there first.

The resulting tables are:

| Table | Purpose |
| --- | --- |
| `raw.accounts` | Loaded source accounts |
| `raw.transactions` | Loaded source transactions |
| `raw.loans` | Loaded source loans |
| `staging.account_360` | Cleaned accounts with transaction totals |
| `mart.loan_risk` | Loans joined to account data with a high-risk indicator |
| `mart.bank_summary` | Aggregated transaction reporting data |

## ELT example

After `raw.accounts` has been loaded, run:

```powershell
python elt.py
```

This performs SQL-side transformation in PostgreSQL and creates `staging.accounts_elt`.

## Optional synthetic data generation

The CSV files are already included. To regenerate them, run `raw_bank.py` from the `data` directory:

```powershell
cd data
python ..\raw_bank.py
cd ..
```

The generator writes `accounts.csv`, `transactions.csv`, and `loans.csv` in the current directory.

## Power BI

Open `dashboard.pbix` in Power BI Desktop. Configure its PostgreSQL source connection and credentials to use `bank_db` and the reporting tables in `mart` as needed.

## Verify the connection

```powershell
python test.py
```

This should print the active PostgreSQL user. The script uses the connection settings in `db.py`.
