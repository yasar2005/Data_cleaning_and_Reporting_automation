import pandas as pd
import re


def load_data(filepath):
    return pd.read_csv(filepath)


def remove_duplicates(df):
    before = len(df)
    df = df.drop_duplicates()
    print(f"[Duplicates] Removed {before - len(df)} duplicate rows.")
    return df


def fix_inconsistent_data(df):
    # Standardize text columns to title case
    for col in ["Name", "Country"]:
        df[col] = df[col].str.strip().str.title()

    # Validate email format — mark invalid as NaN
    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    invalid_emails = ~df["Email"].str.match(email_pattern, na=False)
    df.loc[invalid_emails, "Email"] = None
    print(f"[Inconsistency] Fixed {invalid_emails.sum()} invalid email(s).")

    # Cap unrealistic ages (valid range: 1–100)
    invalid_ages = (df["Age"] < 1) | (df["Age"] > 100)
    df.loc[invalid_ages, "Age"] = None
    print(f"[Inconsistency] Nullified {invalid_ages.sum()} out-of-range age(s).")

    return df


def handle_missing_values(df):
    before = df.isnull().sum().sum()

    # Drop rows missing critical identifier
    df = df.dropna(subset=["Name"])

    # Fill numeric columns with median
    for col in ["Age", "PurchaseAmount"]:
        df[col] = df[col].fillna(df[col].median())

    # Fill remaining string columns with "Unknown"
    df = df.fillna("Unknown")

    after = df.isnull().sum().sum()
    print(f"[Missing Values] Resolved {before - after} missing value(s).")
    return df


def clean(filepath):
    df = load_data(filepath)
    print(f"[Load] {len(df)} rows loaded.\n")

    df = remove_duplicates(df)
    df = fix_inconsistent_data(df)
    df = handle_missing_values(df)

    print(f"\n[Clean] Final dataset: {len(df)} rows.\n")
    return df
