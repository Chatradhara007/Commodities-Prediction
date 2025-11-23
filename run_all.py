#!/usr/bin/env python3
"""
Master pipeline - runs entire analysis
"""
import subprocess
import sys

scripts = [
    ('src/01_extract_monthly.py', 'Extract Monthly Data'),
    ('src/02_extract_annual.py', 'Extract Annual Data'),
    ('src/03_merge_inflation.py', 'Merge with Inflation'),
    ('src/04_visualization.py', 'Create Visualizations'),
    ('src/05_regression_models.py', 'Train Models & Report Accuracy'),
    ('src/06_predict.py', 'Prediction Tool')
]

print("="*80)
print("COMMODITY-INFLATION ANALYSIS PIPELINE")
print("Using ALL 3 World Bank files + Real US CPI Data")
print("="*80)

for i, (script, desc) in enumerate(scripts[:-1], 1):  # Skip prediction tool in auto-run
    print(f"\n[{i}/5] {desc}...")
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
print("  Graphs: outputs/graphs/")
print("  Models: outputs/models/")
print("  Reports: outputs/reports/model_accuracy.csv")
print("\nRun predictions:")
print("  python src/06_predict.py")
