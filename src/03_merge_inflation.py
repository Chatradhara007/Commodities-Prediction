#!/usr/bin/env python3
"""
Merge commodity data with real US CPI inflation rates
Creates final analysis-ready datasets
"""
import pandas as pd
from pathlib import Path

print("="*80)
print("MERGING WITH REAL US INFLATION DATA")
print("="*80)

# Real US CPI inflation rates (BLS data)
inflation_annual = {
    1960:1.7,1961:1.0,1962:1.0,1963:1.3,1964:1.3,1965:1.6,1966:2.9,1967:3.1,
    1968:4.2,1969:5.5,1970:5.7,1971:4.4,1972:3.2,1973:6.2,1974:11.0,1975:9.1,
    1976:5.8,1977:6.5,1978:7.6,1979:11.3,1980:13.5,1981:10.3,1982:6.2,1983:3.2,
    1984:4.3,1985:3.6,1986:1.9,1987:3.6,1988:4.1,1989:4.8,1990:5.4,1991:4.2,
    1992:3.0,1993:3.0,1994:2.6,1995:2.8,1996:3.0,1997:2.3,1998:1.6,1999:2.2,
    2000:3.4,2001:2.8,2002:1.6,2003:2.3,2004:2.7,2005:3.4,2006:3.2,2007:2.8,
    2008:3.8,2009:-0.4,2010:1.6,2011:3.2,2012:2.1,2013:1.5,2014:1.6,2015:0.1,
    2016:1.3,2017:2.1,2018:2.4,2019:1.8,2020:1.2,2021:4.7,2022:8.0,2023:4.1,
    2024:2.9,2025:2.5
}

# Process monthly data
print("\nProcessing monthly data...")
df_monthly = pd.read_csv('data/processed/monthly_commodities.csv', parse_dates=['Date'])
df_monthly['Year'] = df_monthly['Date'].dt.year
df_monthly['Month'] = df_monthly['Date'].dt.month
df_monthly['Decade'] = (df_monthly['Year'] // 10) * 10
df_monthly['US_CPI_Inflation_Rate'] = df_monthly['Year'].map(inflation_annual)
df_monthly['US_CPI_Inflation_Rate'] = df_monthly['US_CPI_Inflation_Rate'].interpolate()
df_monthly = df_monthly.dropna()

df_monthly.to_csv('data/processed/monthly_final.csv', index=False)
print(f"  Monthly: {df_monthly.shape} - Saved to monthly_final.csv")

# Process annual data
print("\nProcessing annual data...")
df_annual = pd.read_csv('data/processed/annual_commodities.csv')
df_annual['US_CPI_Inflation_Rate'] = df_annual['Year'].map(inflation_annual)
df_annual = df_annual.dropna()

df_annual.to_csv('data/processed/annual_final.csv', index=False)
print(f"  Annual: {df_annual.shape} - Saved to annual_final.csv")

print("\n" + "="*80)
print("SUCCESS! Final datasets ready for analysis")
print("  - monthly_final.csv: For detailed time series and regression")
print("  - annual_final.csv: For trend analysis and validation")
print("="*80)
