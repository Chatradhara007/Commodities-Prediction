#!/usr/bin/env python3
"""
Extract monthly commodity data from World Bank CMO Historical Data
Handles real column names and creates processed dataset
"""
import pandas as pd
from pathlib import Path
import sys

print("="*80)
print("EXTRACTING MONTHLY COMMODITY DATA")
print("="*80)

excel_file = Path('data/raw/CMO-Historical-Data-Monthly.xlsx')

if not excel_file.exists():
    print(f"ERROR: File not found: {excel_file}")
    print("Place CMO-Historical-Data-Monthly.xlsx in data/raw/")
    sys.exit(1)

print(f"Reading: {excel_file.name}")

# Read with header at row 4 (World Bank format)
df = pd.read_excel(excel_file, sheet_name='Monthly Prices', header=4)

print(f"  Loaded {len(df)} rows, {len(df.columns)} columns")
print(f"  First 5 column names: {list(df.columns)[:5]}")

# Get date column (usually first column, often unnamed)
date_col = df.columns[0]
print(f"  Date column: '{date_col}'")

# Extract commodities (adjust column names if needed)
commodity_cols = {
    date_col: 'Date',
    'Crude oil, average': 'Oil_Price_USD_bbl',
    'Copper': 'Copper_Price_USD_mt',
    'Gold': 'Gold_Price_USD_oz',
    'Sugar, world': 'Sugar_Price_USD_mt'
}

# Check which columns exist
missing = [col for col in commodity_cols.keys() if col not in df.columns]
if missing:
    print(f"  WARNING: Missing columns: {missing}")
    print(f"  Available columns: {list(df.columns)[:20]}")

# Extract available columns
available_cols = [col for col in commodity_cols.keys() if col in df.columns]
df_monthly = df[available_cols].copy()

# Rename columns
rename_map = {k: v for k, v in commodity_cols.items() if k in available_cols}
df_monthly.columns = [rename_map.get(col, col) for col in df_monthly.columns]

# Parse dates
def parse_wb_date(x):
    s = str(x)
    if 'M' in s:
        parts = s.split('M')
        return pd.Timestamp(year=int(parts[0]), month=int(parts[1]), day=1)
    return pd.to_datetime(s, errors='coerce')

df_monthly['Date'] = df_monthly['Date'].apply(parse_wb_date)

# Convert to numeric
for col in df_monthly.columns:
    if col != 'Date':
        df_monthly[col] = pd.to_numeric(df_monthly[col], errors='coerce')

# Clean
df_monthly = df_monthly.dropna(subset=['Date'])
df_monthly = df_monthly.sort_values('Date').reset_index(drop=True)

# Save
Path('data/processed').mkdir(parents=True, exist_ok=True)
output = 'data/processed/monthly_commodities.csv'
df_monthly.to_csv(output, index=False)

print(f"\nSUCCESS!")
print(f"  Period: {df_monthly['Date'].min()} to {df_monthly['Date'].max()}")
print(f"  Total months: {len(df_monthly)}")
print(f"  Saved: {output}")
print("="*80)
