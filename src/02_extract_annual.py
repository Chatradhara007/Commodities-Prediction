#!/usr/bin/env python3
import pandas as pd
from pathlib import Path
import sys

print("="*80)
print("STEP 2: EXTRACTING ANNUAL DATA (Optional)")
print("="*80)

excel_file = Path('data/raw/CMO-Historical-Data-Annual.xlsx')

if not excel_file.exists():
    print("Annual file not found - SKIPPING (monthly data is sufficient)")
    Path('data/processed').mkdir(parents=True, exist_ok=True)
    pd.DataFrame(columns=['Year','Oil_Price_USD_bbl','Copper_Price_USD_mt',
                          'Gold_Price_USD_oz','Sugar_Price_USD_mt']).to_csv(
        'data/processed/annual_commodities.csv', index=False)
    print("="*80)
    sys.exit(0)

print(f"Reading: {excel_file.name}")

# Try to find the correct header row
df = None
header_row = None

for header_guess in [4, 3, 5, 2, 6, 0]:
    try:
        df_test = pd.read_excel(excel_file, sheet_name=0, header=header_guess, nrows=5)
        if len(df_test.columns) > 3:  # Need at least a few columns
            df = pd.read_excel(excel_file, sheet_name=0, header=header_guess)
            header_row = header_guess
            print(f"  Using header row: {header_guess}")
            break
    except:
        continue

if df is None or len(df.columns) == 0:
    print("Could not read annual file - SKIPPING")
    Path('data/processed').mkdir(parents=True, exist_ok=True)
    pd.DataFrame(columns=['Year','Oil_Price_USD_bbl','Copper_Price_USD_mt',
                          'Gold_Price_USD_oz','Sugar_Price_USD_mt']).to_csv(
        'data/processed/annual_commodities.csv', index=False)
    print("="*80)
    sys.exit(0)

print(f"  Loaded {len(df)} rows, {len(df.columns)} columns")
print(f"  Columns: {list(df.columns)[:10]}")

# Get year column
year_col = df.columns[0]

# Find commodity columns flexibly
cols_to_extract = {year_col: 'Year'}
commodities = {
    'oil': 'Oil_Price_USD_bbl',
    'copper': 'Copper_Price_USD_mt',
    'gold': 'Gold_Price_USD_oz',
    'sugar': 'Sugar_Price_USD_mt'
}

for search_term, output_name in commodities.items():
    for col in df.columns:
        if search_term.lower() in str(col).lower():
            cols_to_extract[col] = output_name
            break

if len(cols_to_extract) < 2:
    print(f"Not enough commodity columns found - SKIPPING")
    pd.DataFrame(columns=['Year','Oil_Price_USD_bbl','Copper_Price_USD_mt',
                          'Gold_Price_USD_oz','Sugar_Price_USD_mt']).to_csv(
        'data/processed/annual_commodities.csv', index=False)
    sys.exit(0)

df_annual = df[list(cols_to_extract.keys())].copy()
df_annual.columns = list(cols_to_extract.values())

for col in df_annual.columns:
    df_annual[col] = pd.to_numeric(df_annual[col], errors='coerce')

df_annual = df_annual.dropna(subset=['Year'])
df_annual = df_annual.sort_values('Year').reset_index(drop=True)

Path('data/processed').mkdir(parents=True, exist_ok=True)
df_annual.to_csv('data/processed/annual_commodities.csv', index=False)

print(f"SUCCESS: {len(df_annual)} years extracted")
print(f"  Columns: {list(df_annual.columns)}")
print("="*80)
