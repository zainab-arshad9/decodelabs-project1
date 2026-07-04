"""
DecodeLabs - Project 1: Data Cleaning & Preparation
-----------------------------------------------------
Cleans the raw orders dataset by:
  1. Handling missing values (CouponCode)
  2. Verifying there are no duplicate Order IDs
  3. Verifying/standardizing date format (ISO 8601)
  4. Enforcing 2-decimal numeric precision on price fields
  5. Producing a verification report + change log
"""

import pandas as pd

RAW_PATH = "data/raw_data.csv"
OUTPUT_PATH = "output/cleaned_data.csv"

def load_data(path):
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} rows, {len(df.columns)} columns.")
    return df

def explore(df):
    print("\n--- INITIAL EXPLORATION ---")
    print("Nulls per column:\n", df.isnull().sum())
    print("Duplicate OrderIDs:", df['OrderID'].duplicated().sum())
    print("Duplicate full rows:", df.duplicated().sum())

def handle_missing_values(df):
    before = df['CouponCode'].isnull().sum()
    df['CouponCode'] = df['CouponCode'].fillna('None')
    print(f"\nImputed {before} missing CouponCode values with 'None'.")
    return df

def remove_duplicates(df):
    before = len(df)
    df = df.drop_duplicates(subset='OrderID', keep='first')
    removed = before - len(df)
    print(f"Removed {removed} duplicate OrderID rows.")
    return df

def standardize_dates(df):
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce').dt.strftime('%Y-%m-%d')
    bad_dates = df['Date'].isnull().sum()
    print(f"Standardized Date column to ISO 8601. Unparseable dates: {bad_dates}")
    return df

def standardize_numeric_precision(df):
    for col in ['UnitPrice', 'TotalPrice']:
        df[col] = df[col].round(2)
    print("Enforced 2-decimal precision on UnitPrice and TotalPrice.")
    return df

def standardize_text_fields(df):
    text_cols = ['Product', 'ShippingAddress', 'PaymentMethod', 'OrderStatus', 'ReferralSource']
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()
    print("Trimmed whitespace on text columns.")
    return df

def verify_quality_gate(df):
    dup_ids = df['OrderID'].duplicated().sum()
    bad_dates = pd.to_datetime(df['Date'], errors='coerce').isnull().sum()
    print("\n--- QUALITY GATE (Project 2 threshold) ---")
    print(f"Duplicate OrderIDs: {dup_ids}  -> {'PASS' if dup_ids == 0 else 'FAIL'}")
    print(f"Malformed dates:    {bad_dates}  -> {'PASS' if bad_dates == 0 else 'FAIL'}")
    return dup_ids == 0 and bad_dates == 0

def main():
    df = load_data(RAW_PATH)
    explore(df)

    df = handle_missing_values(df)
    df = remove_duplicates(df)
    df = standardize_dates(df)
    df = standardize_numeric_precision(df)
    df = standardize_text_fields(df)

    passed = verify_quality_gate(df)

    df.to_csv(OUTPUT_PATH, index=False)
    print(f"\nSaved cleaned dataset to {OUTPUT_PATH}")
    print("Verification gate:", "PASSED ✅" if passed else "FAILED ❌ — fix before submitting")

if __name__ == "__main__":
    main()
    