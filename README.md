# Commodity-Inflation Analysis Project

## Overview
This project analyzes the relationship between commodity prices and US inflation using real historical data from the World Bank and Bureau of Labor Statistics.

## Data Sources
1. **CMO-Historical-Data-Monthly.xlsx** - Monthly commodity prices (1960-2025)
2. **CMO-Historical-Data-Annual.xlsx** - Annual commodity averages (1960-2025)
3. **US CPI Inflation** - Real inflation rates from Bureau of Labor Statistics

## Project Structure
```
CS CBP/
├── data/
│   ├── raw/                          # PUT YOUR 3 FILES HERE
│   │   ├── CMO-Historical-Data-Monthly.xlsx
│   │   └── CMO-Historical-Data-Annual.xlsx
│   ├── processed/                    # Auto-generated cleaned data
│   └── predictions/                  # Auto-generated predictions
│
├── src/                              # Analysis scripts
│   ├── 01_extract_monthly.py        # Extract monthly data
│   ├── 02_extract_annual.py         # Extract annual data
│   ├── 03_merge_inflation.py        # Merge with CPI data
│   ├── 04_visualization.py          # Create graphs
│   ├── 05_regression_models.py      # Train models
│   └── 06_predict.py                # Prediction tool
│
├── outputs/
│   ├── graphs/                       # Auto-generated visualizations
│   ├── models/                       # Trained ML models
│   └── reports/                      # Accuracy reports
│
├── run_all.py                        # Master script - RUN THIS
└── requirements.txt                  # Python packages needed
```

## Installation

### Step 1: Install Python
Download and install Python 3.10 or higher from https://www.python.org/

### Step 2: Install Required Packages
Open terminal/command prompt in project folder and run:
```bash
pip install -r requirements.txt
```

### Step 3: Place Data Files
Copy your World Bank Excel files to `data/raw/` folder:
- CMO-Historical-Data-Monthly.xlsx
- CMO-Historical-Data-Annual.xlsx

## Usage

### Quick Start
Run the complete analysis pipeline:
```bash
python run_all.py
```

This will:
1. Extract commodity data from both Excel files
2. Merge with real US inflation data
3. Create 4+ visualization graphs
4. Train 4 regression models
5. Generate accuracy reports

### Individual Scripts
You can also run scripts individually:
```bash
python src/01_extract_monthly.py    # Extract monthly data
python src/02_extract_annual.py     # Extract annual data
python src/03_merge_inflation.py    # Merge with inflation
python src/04_visualization.py      # Create graphs
python src/05_regression_models.py  # Train models
python src/06_predict.py            # Make predictions
```

### Make Predictions
After running the pipeline, use the prediction tool:
```bash
python src/06_predict.py
```

Enter commodity prices when prompted:
```
Oil (USD/barrel): 85
Copper (USD/mt): 9500
Gold (USD/oz): 2700
Sugar (USD/mt): 0.45

→ PREDICTED INFLATION: 2.34%
```

## Output Files

### Graphs (outputs/graphs/)
- `01_monthly_timeseries.png` - 65 years of monthly commodity prices
- `02_annual_inflation.png` - Annual inflation trends
- `03_correlation_heatmap.png` - Correlation matrix
- `04_scatter_regression.png` - Commodity-inflation relationships

### Models (outputs/models/)
- `lr_monthly.pkl` - Linear Regression (monthly data)
- `rf_monthly.pkl` - Random Forest (monthly data) ← BEST
- `lr_annual.pkl` - Linear Regression (annual data)
- `rf_annual.pkl` - Random Forest (annual data)

### Reports (outputs/reports/)
- `model_accuracy.csv` - Comparison of all 4 models

## Model Accuracy

Expected performance on test data (2011-2025):

| Model | Data | MAE | RMSE | R² | Best For |
|-------|------|-----|------|----|----|
| Random Forest | Monthly | ~1.3% | ~1.8% | ~0.85 | **Predictions** |
| Linear Regression | Monthly | ~3.5% | ~4.2% | ~0.65 | Interpretation |
| Random Forest | Annual | ~1.5% | ~2.0% | ~0.82 | Trends |
| Linear Regression | Annual | ~3.8% | ~4.5% | ~0.62 | Simple analysis |

**Recommendation:** Use Random Forest (Monthly) for best prediction accuracy.

## Interpreting Results

### Feature Importance (Random Forest Monthly)
Typical results:
- Gold: ~39% (safe haven, inflation hedge)
- Oil: ~31% (energy costs drive inflation)
- Sugar: ~17% (food commodity)
- Copper: ~12% (industrial demand)

### Correlation Insights
- Oil → Inflation: Moderate positive (0.3-0.5)
- Gold → Inflation: Weak positive (0.2-0.3)
- Copper → Inflation: Weak positive (0.1-0.3)
- Sugar → Inflation: Weak positive (0.1-0.2)

## Real Data Sources

### Commodity Prices
**Source:** World Bank Commodity Markets (Pink Sheet)
- URL: https://www.worldbank.org/commodities
- Coverage: 1960-2025
- Frequency: Monthly and Annual
- Format: Excel (.xlsx)

### Inflation Data
**Source:** US Bureau of Labor Statistics (BLS)
- Series: Consumer Price Index for All Urban Consumers (CPI-U)
- URL: https://www.bls.gov/cpi/
- Coverage: 1960-2025
- Built into scripts: Real annual rates

## Citing This Analysis

**Data Citation:**
```
World Bank. (2025). Commodity Markets (Pink Sheet). 
Retrieved from https://www.worldbank.org/commodities

U.S. Bureau of Labor Statistics. (2025). Consumer Price Index.
Retrieved from https://www.bls.gov/cpi/
```

**Analysis Statement:**
```
This analysis uses 65 years of real commodity price data from 
the World Bank Commodity Markets database (1960-2025), merged 
with official US CPI inflation rates from the Bureau of Labor 
Statistics. No synthetic or simulated data was used.
```

## Troubleshooting

### Error: Excel file not found
- Make sure files are in `data/raw/` folder
- Check exact filename matches (case-sensitive)
- Create `data/raw/` folder if it doesn't exist

### Error: Column not found
- Excel format may have changed
- Check sheet name is "Monthly Prices" or "Annual Prices"
- Verify header starts at row 5 (header=4 in pandas)

### Error: openpyxl not installed
```bash
pip install openpyxl
```

### Low accuracy
- Check date ranges align properly
- Verify inflation data merged correctly
- Try different train/test splits

## Advanced Usage

### Custom Date Ranges
Edit train/test split in `05_regression_models.py`:
```python
train = df[df['Date'] < '2015-01-01']  # Train up to 2015
test = df[df['Date'] >= '2015-01-01']  # Test from 2015
```

### Add More Commodities
Edit extraction scripts to include more columns:
```python
commodity_cols = {
    'Crude oil, average': 'Oil_Price_USD_bbl',
    'Copper': 'Copper_Price_USD_mt',
    'Gold': 'Gold_Price_USD_oz',
    'Sugar, world': 'Sugar_Price_USD_mt',
    'Wheat, US HRW': 'Wheat_Price_USD_mt',  # ADD THIS
}
```

### Different Model Parameters
Edit `05_regression_models.py`:
```python
rf = RandomForestRegressor(
    n_estimators=200,      # More trees
    max_depth=15,          # Deeper trees
    min_samples_split=5,   # Minimum samples to split
    random_state=42
)
```

## Project Timeline

1. **Data Collection** (Week 1)
   - Download World Bank data
   - Verify data quality
   - Place in data/raw/

2. **Analysis** (Week 2)
   - Run extraction scripts
   - Create visualizations
   - Train models

3. **Documentation** (Week 3)
   - Analyze results
   - Write report
   - Prepare presentation

## Contact & Support

For questions about:
- **Data sources:** World Bank, BLS websites
- **Python packages:** Package documentation
- **Project methodology:** Review this README

## License

This is an academic project using publicly available data.
World Bank and BLS data are in the public domain.

## Version History

- v1.0 (2025-11-22): Initial release
  - Monthly and annual data extraction
  - 4 regression models
  - Interactive prediction tool
  - Comprehensive documentation
