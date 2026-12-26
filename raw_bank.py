"""Creates synthetic bank data: accounts.csv, transactions.csv, loans.csv.
Uses only the Python standard library. Run: python generate_bank_data.py
"""
import csv
import random
from datetime import date, timedelta

random.seed(42)  # same data on every run
END = date(2026, 11, 30)

FIRST = ["Aarav", "Ananya", "Arjun", "Bhavana", "Chetan", "Deepa", "Farhan", "Divya",
         "Ganesh", "Harini", "Imran", "Kavya", "Kiran", "Lakshmi", "Manoj", "Meera",
         "Naveen", "Pooja", "Rahul", "Sneha", "Suresh", "Priya", "Vikram", "Joseph"]
LAST = ["Rao", "Sharma", "Gowda", "Shetty", "Nair", "Patil", "Reddy", "Iyer",
        "Khan", "Hegde", "Kulkarni", "Das", "Fernandes", "Gupta", "Bhat", "Naik"]
# branch: (code, city, region)
BRANCHES = {
    "MG Road": ("BR001", "Bengaluru", "South"),
    "Jayanagar": ("BR002", "Bengaluru", "South"),
    "Shivamogga Main": ("BR003", "Shivamogga", "South"),
    "Andheri": ("BR004", "Mumbai", "West"),
    "Kothrud": ("BR005", "Pune", "West"),
    "Connaught Place": ("BR006", "Delhi", "North"),
    "Salt Lake": ("BR007", "Kolkata", "East"),
    "Anna Nagar": ("BR008", "Chennai", "South"),
}


def rand_date(start, end=END):
    return start + timedelta(days=random.randint(0, (end - start).days))


def write_csv(filename, rows):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"{filename}: {len(rows)} rows")


accounts = []
for i, acc_no in enumerate(random.sample(range(10**11, 10**12), 1000), start=1):
    name = f"{random.choice(FIRST)} {random.choice(LAST)}"
    branch = random.choice(list(BRANCHES))
    code, city, region = BRANCHES[branch]
    opened = rand_date(date(2015, 1, 1))
    dob = rand_date(date(1955, 1, 1), date(1996, 12, 31))
    mode = random.choices(["Online", "Offline"],
                          weights=[7, 3] if opened.year >= 2021 else [3, 7])[0]
    acc_type = random.choices(["Savings", "Current", "Salary", "Fixed Deposit"],
                              weights=[55, 15, 20, 10])[0]
    kyc = random.choices(["Yes", "No"], weights=[85, 15])[0]
    status = random.choices(["Active", "Dormant", "Closed"], weights=[85, 11, 4])[0]

    # Deliberate dirty data, so the ETL has something to clean
    if random.random() < 0.05:
        name = f"  {name.upper()} "
    branch_text = branch.lower() if random.random() < 0.05 else branch
    email = f"user{i}@example.com" if random.random() > 0.04 else ""

    accounts.append({
        "customer_id": f"CUST{i:05d}",
        "account_no": str(acc_no),
        "name": name,
        "date_of_birth": dob.isoformat(),
        "email": email,
        "occupation": random.choice(["Salaried", "Business", "Farmer",
                                     "Student", "Retired", "Self-employed"]),
        "annual_income": random.randrange(120000, 2500000, 5000),
        "branch_code": code,
        "branch_name": branch_text,
        "city": city,
        "region": region,
        "account_opened_on": opened.isoformat(),
        "opening_mode": mode,
        "account_type": acc_type,
        "kyc_done": kyc,
        "balance": round(random.lognormvariate(10.5, 1.0), 2),
        "status": status,
    })


transactions = []
for i in range(1, 1001):
    acc = random.choice(accounts)
    opened = date.fromisoformat(acc["account_opened_on"])
    transactions.append({
        "txn_id": f"TXN{i:06d}",
        "account_no": acc["account_no"],
        "txn_date": rand_date(max(opened, date(2025, 1, 1)) if opened <= END else opened).isoformat(),
        "txn_type": random.choice(["Deposit", "Withdrawal", "Transfer"]),
        "channel": random.choices(["UPI", "Net Banking", "ATM", "Branch"],
                                  weights=[50, 20, 18, 12])[0],
        "amount": round(random.uniform(100, 75000), 2),
        "txn_status": random.choices(["Success", "Failed"], weights=[95, 5])[0],
    })

loans = []
for i, acc in enumerate(random.sample(accounts, 600), start=1):
    opened = date.fromisoformat(acc["account_opened_on"])
    loans.append({
        "loan_id": f"LN{i:05d}",
        "account_no": acc["account_no"],
        "loan_type": random.choice(["Home", "Personal", "Vehicle", "Education", "Agriculture"]),
        "loan_amount": random.randrange(50000, 5000000, 10000),
        "interest_rate": round(random.uniform(7.0, 16.0), 2),
        "disbursed_on": rand_date(opened).isoformat(),
        "loan_status": random.choices(["Active", "Closed", "Defaulted"], weights=[70, 24, 6])[0],
    })

write_csv("accounts.csv", accounts)
write_csv("transactions.csv", transactions)
write_csv("loans.csv", loans)