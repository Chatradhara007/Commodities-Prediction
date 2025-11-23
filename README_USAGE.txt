
COMMODITY-INFLATION ANALYSIS - COMPLETE PACKAGE
================================================================================

This package analyzes commodity prices and inflation using:
  - CMO-Historical-Data-Monthly.xlsx (monthly prices 1960-2025)
  - CMO-Historical-Data-Annual.xlsx (annual averages)
  - Real US CPI inflation from BLS

SETUP:
1. Place all 3 files in data/raw/
2. Install: pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
3. Run: python run_all.py

OUTPUT:
- Graphs in outputs/graphs/
- Models in outputs/models/ (4 models: LR/RF for monthly/annual)
- Accuracy report: outputs/reports/model_accuracy.csv

PREDICTION:
Run: python src/06_predict.py
Enter your commodity prices, get inflation prediction

ACCURACY:
All models report MAE, RMSE, and R² on test data (2011-2025)
Check outputs/reports/model_accuracy.csv for comparison

SOURCES:
- Commodity data: World Bank Commodity Markets (Pink Sheet)
- Inflation: US Bureau of Labor Statistics CPI-U
- NO SYNTHETIC DATA - all real historical data
