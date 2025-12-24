import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def load_users():
    users_path = BASE_DIR / "data" / "users.csv"
    df = pd.read_csv(users_path)

    df.columns = df.columns.str.strip().str.lower().str.replace("\ufeff", "")

    required_cols = {"id", "first_name", "last_name"}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"Users CSV missing columns: {df.columns.tolist()}")

    df["first_name"] = df["first_name"].astype(str).str.strip().str.lower()
    df["last_name"] = df["last_name"].astype(str).str.strip().str.lower()

    return df


def load_transactions():
    transactions_path = BASE_DIR / "data" / "transactions.csv"
    df = pd.read_csv(transactions_path)

    df.columns = df.columns.str.strip().str.lower().str.replace("\ufeff", "")

    required_cols = {"id", "description"}
    if not required_cols.issubset(df.columns):
        raise ValueError(f"Transactions CSV missing columns: {df.columns.tolist()}")

    df["description"] = df["description"].astype(str).str.lower()

    return df
