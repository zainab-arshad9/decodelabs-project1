# Project 1: Data Cleaning & Preparation

**DecodeLabs Data Analytics Internship — 2026 Batch**

## 📋 Overview
This project is the foundation phase of my Data Analytics internship at DecodeLabs. The goal was to take a raw, messy e-commerce orders dataset and clean it into a reliable, analysis-ready source of truth — handling missing values, verifying data integrity, and standardizing formats.

## 🎯 Objective
Clean a raw dataset (1,200 e-commerce order records) by:
- Identifying and handling missing/null values
- Verifying there are zero duplicate records
- Standardizing date formats and numeric precision
- Documenting every change made

## 🛠️ Tools Used
- **Python 3.14**
- **pandas** — for data loading, cleaning, and transformation
- **Git & GitHub** — for version control

## 📁 Project Structure
```
decodelabs-project1/
├── data/
│   └── raw_data.csv          # Original raw dataset
├── output/
│   └── cleaned_data.csv      # Cleaned, final dataset
├── clean_data.py             # Data cleaning script
├── CHANGELOG.md              # Log of all cleaning changes made
└── README.md                 # This file
```

## 🔍 What Was Cleaned
| Issue | Action Taken |
|---|---|
| Missing `CouponCode` values (309 rows) | Imputed with `'None'` to represent "no coupon applied" |
| Duplicate Order IDs | Verified — 0 found |
| Date format | Verified — already ISO 8601 (YYYY-MM-DD) |
| Numeric precision | Enforced 2 decimal places on `UnitPrice` and `TotalPrice` |
| Text formatting | Trimmed whitespace across all text columns |

Full details are documented in [CHANGELOG.md](./CHANGELOG.md).

## ✅ Quality Verification
Before completion, the dataset was verified against the required quality gate:
- **Duplicate Order IDs:** 0 ✅
- **Incorrectly formatted dates:** 0 ✅

## 🚀 How to Run
1. Clone this repository
2. Install pandas: `pip install pandas`
3. Run the script: `python clean_data.py`
4. Cleaned output will be saved to `output/cleaned_data.csv`

## 💡 What I Learned
This was my first hands-on project setting up a complete data workflow from scratch — including installing Python and Git, writing a pandas-based cleaning pipeline, and using version control to track my work.
