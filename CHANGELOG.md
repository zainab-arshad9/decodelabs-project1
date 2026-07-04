# Data Cleaning Change Log — Project 1

**Dataset:** raw_data.csv (1200 rows, 14 columns)
**Cleaned by:** Zaina
**Date:** July 4, 2026

| Change ID | Description | Impact | Status |
|-----------|-------------|--------|--------|
| CR001 | Imputed missing `CouponCode` values with `'None'` | Preserved 309 records that had no coupon applied, instead of dropping them | Resolved |
| CR002 | Checked for duplicate `OrderID` values | 0 duplicates found — no rows removed | Verified |
| CR003 | Standardized `Date` column to ISO 8601 (YYYY-MM-DD) | 0 malformed dates found — format was already correct | Verified |
| CR004 | Enforced 2-decimal precision on `UnitPrice` and `TotalPrice` | Ensures consistent currency formatting across all rows | Resolved |
| CR005 | Trimmed whitespace on text fields | Prevents hidden formatting inconsistencies | Resolved |

## Verification Gate (required for Project 2)
- Duplicate Order IDs: **0** ✅
- Incorrectly formatted dates: **0** ✅