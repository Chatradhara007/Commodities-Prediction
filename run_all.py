#!/usr/bin/env python3
"""
Master pipeline - Monthly data analysis
Runs complete commodity-inflation analysis using monthly data
"""
import subprocess
import sys

scripts = [
    ('src/01_extract_monthly.py', 'Extract Monthly Data'),
    ('src/02_merge_inflation.py', 'Merge with Inflation'),
    ('src/03_visualization.py', 'Create Visualizations'),
    ('src/04_regression_models.py', 'Train Models & Report Accuracy'),
]

print("="*80)
print("COMMODITY-INFLATION ANALYSIS PIPELINE")
print("Monthly Data Analysis (1960-2025)")
print("="*80)

for i, (script, desc) in enumerate(scripts, 1):
    print(f"\n[{i}/4] {desc}...")
    result = subprocess.run([sys.executable, script], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"ERROR in {script}:")
        print(result.stderr)
        sys.exit(1)
    print(result.stdout)

print("\n" + "="*80)
print("PIPELINE COMPLETE!")
print("="*80)
print("\nOutputs:")
print("  Data: data/processed/monthly_final.csv")
print("  Graphs: outputs/graphs/")
print("  Models: outputs/models/")
print("  Reports: outputs/reports/accuracy.csv")
print("\nRun predictions:")
print("  python src/05_predict.py")
