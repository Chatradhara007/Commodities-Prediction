#!/usr/bin/env python3
"""
Advanced Prediction Tool - Predict inflation 1 year ahead
Includes trend analysis and scenario analysis
"""
import pandas as pd
import numpy as np
import pickle
from pathlib import Path

model = pickle.load(open('outputs/models/rf_model.pkl', 'rb'))

print("="*80)
print("ADVANCED INFLATION PREDICTION - 1 YEAR AHEAD")
print("="*80)

print("""
Choose prediction method:

1. Manual Input (you enter commodity prices)
2. Trend Analysis (automatic - based on recent data)
3. Scenario Analysis (pre-built scenarios)
4. Expert Consensus (use forecasted prices)
""")

choice = input("Enter choice (1-4): ").strip()

if choice == "1":
    print("\n" + "="*80)
    print("METHOD 1: MANUAL INPUT")
    print("="*80)
    print("Enter expected commodity prices for next year:\n")

    oil = input("Oil (USD/barrel) [100]: ")
    oil = float(oil) if oil.strip() else 100.0

    copper = input("Copper (USD/mt) [9500]: ")
    copper = float(copper) if copper.strip() else 9500.0

    gold = input("Gold (USD/oz) [2600]: ")
    gold = float(gold) if gold.strip() else 2600.0

    sugar = input("Sugar (USD/mt) [0.50]: ")
    sugar = float(sugar) if sugar.strip() else 0.50

    pred = model.predict([[oil, copper, gold, sugar]])[0]

    print("\n" + "="*80)
    print("PREDICTED INFLATION (NEXT YEAR): {:.2f}%".format(pred))
    print("="*80)
    print(f"\nAssumptions:")
    print(f"  Oil: ${oil}/barrel")
    print(f"  Copper: ${copper}/mt")
    print(f"  Gold: ${gold}/oz")
    print(f"  Sugar: ${sugar}/mt")

elif choice == "2":
    print("\n" + "="*80)
    print("METHOD 2: TREND ANALYSIS")
    print("="*80)

    # Load data
    df = pd.read_csv('data/processed/monthly_final.csv', parse_dates=['Date'])

    # Get last 12 months
    recent = df.tail(12)

    print("\nAnalyzing last 12 months of data...")
    print(f"Date range: {recent['Date'].min().strftime('%Y-%m')} to {recent['Date'].max().strftime('%Y-%m')}")

    # Calculate trends
    oil_trend = (recent['Oil_Price_USD_bbl'].iloc[-1] - recent['Oil_Price_USD_bbl'].iloc[0]) / 12
    copper_trend = (recent['Copper_Price_USD_mt'].iloc[-1] - recent['Copper_Price_USD_mt'].iloc[0]) / 12
    gold_trend = (recent['Gold_Price_USD_oz'].iloc[-1] - recent['Gold_Price_USD_oz'].iloc[0]) / 12
    sugar_trend = (recent['Sugar_Price_USD_mt'].iloc[-1] - recent['Sugar_Price_USD_mt'].iloc[0]) / 12

    # Forecast next 12 months
    oil_forecast = recent['Oil_Price_USD_bbl'].iloc[-1] + (oil_trend * 12)
    copper_forecast = recent['Copper_Price_USD_mt'].iloc[-1] + (copper_trend * 12)
    gold_forecast = recent['Gold_Price_USD_oz'].iloc[-1] + (gold_trend * 12)
    sugar_forecast = recent['Sugar_Price_USD_mt'].iloc[-1] + (sugar_trend * 12)

    pred = model.predict([[oil_forecast, copper_forecast, gold_forecast, sugar_forecast]])[0]

    print("\n" + "="*80)
    print("PREDICTED INFLATION (NEXT YEAR): {:.2f}%".format(pred))
    print("="*80)
    print(f"\nForecasted Commodity Prices (12 months trend extrapolation):")
    print(f"  Oil: ${oil_forecast:.2f}/barrel (trend: ${oil_trend:+.2f}/month)")
    print(f"  Copper: ${copper_forecast:.2f}/mt (trend: ${copper_trend:+.2f}/month)")
    print(f"  Gold: ${gold_forecast:.2f}/oz (trend: ${gold_trend:+.2f}/month)")
    print(f"  Sugar: ${sugar_forecast:.4f}/mt (trend: ${sugar_trend:+.4f}/month)")

elif choice == "3":
    print("\n" + "="*80)
    print("METHOD 3: SCENARIO ANALYSIS")
    print("="*80)

    scenarios = {
        "Mild Growth": [95, 9200, 2550, 0.48],
        "Strong Recovery": [110, 9800, 2700, 0.55],
        "Recession": [60, 8000, 2200, 0.35],
        "Stagflation": [130, 10000, 2900, 0.65],
        "Status Quo": [100, 9500, 2600, 0.50]
    }

    print("\nScenario Analysis Results:\n")
    print("{:<20} {:<15} {:<15} {:<15} {:<15} {:<15}".format(
        "Scenario", "Oil", "Copper", "Gold", "Sugar", "Inflation %"))
    print("-" * 95)

    results = []
    for name, prices in scenarios.items():
        pred = model.predict([prices])[0]
        print("{:<20} ${:<14.0f} ${:<14.0f} ${:<14.0f} ${:<14.2f} {:<14.2f}%".format(
            name, prices[0], prices[1], prices[2], prices[3], pred))
        results.append((name, pred))

    print("\n" + "="*80)
    print("INTERPRETATION:")
    print("="*80)
    min_scenario = min(results, key=lambda x: x[1])
    max_scenario = max(results, key=lambda x: x[1])

    print(f"\nBest Case ({min_scenario[0]}): {min_scenario[1]:.2f}% inflation")
    print(f"Worst Case ({max_scenario[0]}): {max_scenario[1]:.2f}% inflation")
    print(f"Range: {max_scenario[1] - min_scenario[1]:.2f} percentage points")

elif choice == "4":
    print("\n" + "="*80)
    print("METHOD 4: EXPERT CONSENSUS")
    print("="*80)
    print("""
Expert forecasts (World Bank, IMF, Oil Futures):
  Oil: $85-$105 (consensus: $95)
  Copper: $8500-$10000 (consensus: $9300)
  Gold: $2400-$2800 (consensus: $2600)
  Sugar: $0.40-$0.60 (consensus: $0.50)
    """)

    oil = 95.0
    copper = 9300.0
    gold = 2600.0
    sugar = 0.50

    pred = model.predict([[oil, copper, gold, sugar]])[0]

    print("\n" + "="*80)
    print("PREDICTED INFLATION (NEXT YEAR): {:.2f}%".format(pred))
    print("="*80)
    print(f"\nBased on expert consensus prices:")
    print(f"  Oil: ${oil}/barrel")
    print(f"  Copper: ${copper}/mt")
    print(f"  Gold: ${gold}/oz")
    print(f"  Sugar: ${sugar}/mt")
    print(f"\nNote: Expert forecasts tend to be more reliable for 1-year predictions")

print("\n" + "="*80)
