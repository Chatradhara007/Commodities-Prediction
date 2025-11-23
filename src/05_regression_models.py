#!/usr/bin/env python3
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle
from pathlib import Path

Path('outputs/models').mkdir(parents=True, exist_ok=True)
Path('outputs/reports').mkdir(parents=True, exist_ok=True)

df = pd.read_csv('data/processed/monthly_final.csv', parse_dates=['Date'])
features = ['Oil_Price_USD_bbl','Copper_Price_USD_mt','Gold_Price_USD_oz','Sugar_Price_USD_mt']
target = 'US_CPI_Inflation_Rate'

train = df[df['Date'] < '2011-01-01']
test = df[df['Date'] >= '2011-01-01']
X_train, y_train = train[features], train[target]
X_test, y_test = test[features], test[target]

print("="*80)
print("TRAINING MODELS")
print("="*80)
print(f"Train: {len(X_train)} months | Test: {len(X_test)} months")

# Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)
y_pred_lr = lr.predict(X_test)
mae_lr = mean_absolute_error(y_test, y_pred_lr)
rmse_lr = np.sqrt(mean_squared_error(y_test, y_pred_lr))
r2_lr = r2_score(y_test, y_pred_lr)
pickle.dump(lr, open('outputs/models/lr_model.pkl','wb'))

print(f"\nLinear Regression:")
print(f"  MAE:  {mae_lr:.4f}%")
print(f"  RMSE: {rmse_lr:.4f}%")
print(f"  R2:   {r2_lr:.4f}")

# Random Forest
rf = RandomForestRegressor(n_estimators=100, random_state=42, max_depth=10)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)
mae_rf = mean_absolute_error(y_test, y_pred_rf)
rmse_rf = np.sqrt(mean_squared_error(y_test, y_pred_rf))
r2_rf = r2_score(y_test, y_pred_rf)
pickle.dump(rf, open('outputs/models/rf_model.pkl','wb'))

print(f"\nRandom Forest:")
print(f"  MAE:  {mae_rf:.4f}%")
print(f"  RMSE: {rmse_rf:.4f}%")
print(f"  R2:   {r2_rf:.4f}")

print(f"\nFeature Importance (Random Forest):")
for feat, imp in zip(features, rf.feature_importances_):
    print(f"  {feat}: {imp*100:.2f}%")

# Save comparison
results = pd.DataFrame({
    'Model': ['Linear Regression', 'Random Forest'],
    'MAE': [mae_lr, mae_rf],
    'RMSE': [rmse_lr, rmse_rf],
    'R2': [r2_lr, r2_rf]
})
results.to_csv('outputs/reports/accuracy.csv', index=False)

print(f"\nSaved: outputs/reports/accuracy.csv")
print("="*80)
