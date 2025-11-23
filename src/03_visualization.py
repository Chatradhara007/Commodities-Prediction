#!/usr/bin/env python3
"""
Enhanced Visualization Script - ALL plot types
Creates 10+ comprehensive graphs for analysis
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

Path('outputs/graphs').mkdir(parents=True, exist_ok=True)
df = pd.read_csv('data/processed/monthly_final.csv', parse_dates=['Date'])
df['Year'] = df['Date'].dt.year
df['Decade'] = (df['Year'] // 10) * 10

print("="*80)
print("CREATING COMPREHENSIVE VISUALIZATIONS")
print("="*80)

features = ['Oil_Price_USD_bbl', 'Copper_Price_USD_mt', 'Gold_Price_USD_oz', 'Sugar_Price_USD_mt']

# ============================================================================
# 1. TIME SERIES PLOT (Line plot)
# ============================================================================
print("\n[1/10] Time Series Plot...")
fig, axes = plt.subplots(5, 1, figsize=(16, 18))

axes[0].plot(df['Date'], df['Oil_Price_USD_bbl'], 'b-', linewidth=0.8)
axes[0].set_title('Oil Prices (1960-2025)', fontweight='bold', fontsize=12)
axes[0].set_ylabel('USD/barrel')
axes[0].grid(True, alpha=0.3)

axes[1].plot(df['Date'], df['Copper_Price_USD_mt'], color='orange', linewidth=0.8)
axes[1].set_title('Copper Prices (1960-2025)', fontweight='bold', fontsize=12)
axes[1].set_ylabel('USD/mt')
axes[1].grid(True, alpha=0.3)

axes[2].plot(df['Date'], df['Gold_Price_USD_oz'], color='gold', linewidth=0.8)
axes[2].set_title('Gold Prices (1960-2025)', fontweight='bold', fontsize=12)
axes[2].set_ylabel('USD/oz')
axes[2].grid(True, alpha=0.3)

axes[3].plot(df['Date'], df['Sugar_Price_USD_mt'], color='brown', linewidth=0.8)
axes[3].set_title('Sugar Prices (1960-2025)', fontweight='bold', fontsize=12)
axes[3].set_ylabel('USD/mt')
axes[3].grid(True, alpha=0.3)

axes[4].plot(df['Date'], df['US_CPI_Inflation_Rate'], 'r-', linewidth=0.8)
axes[4].set_title('US CPI Inflation Rate (1960-2025)', fontweight='bold', fontsize=12)
axes[4].set_ylabel('Inflation (%)')
axes[4].axhline(2, color='green', linestyle='--', alpha=0.5, label='2% Target')
axes[4].axhline(0, color='black', linestyle='-', alpha=0.3)
axes[4].legend()
axes[4].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('outputs/graphs/01_timeseries.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 01_timeseries.png")

# ============================================================================
# 2. CORRELATION HEATMAP
# ============================================================================
print("[2/10] Correlation Heatmap...")
cols = features + ['US_CPI_Inflation_Rate']
labels = ['Oil', 'Copper', 'Gold', 'Sugar', 'Inflation']
corr = df[cols].corr()
corr.index = labels
corr.columns = labels

plt.figure(figsize=(10, 8))
sns.heatmap(corr, annot=True, fmt='.3f', cmap='RdYlBu_r', center=0, 
            square=True, linewidths=2, cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix: Commodities vs Inflation', fontweight='bold', fontsize=14, pad=20)
plt.tight_layout()
plt.savefig('outputs/graphs/02_correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 02_correlation_heatmap.png")

# ============================================================================
# 3. SCATTER PLOTS (with regression lines)
# ============================================================================
print("[3/10] Scatter Plots with Regression...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

for ax, feature, label in zip(axes.flat, features, ['Oil', 'Copper', 'Gold', 'Sugar']):
    # Scatter
    ax.scatter(df[feature], df['US_CPI_Inflation_Rate'], alpha=0.4, s=10, color='steelblue')

    # Regression line
    z = np.polyfit(df[feature], df['US_CPI_Inflation_Rate'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(df[feature].min(), df[feature].max(), 100)
    ax.plot(x_line, p(x_line), 'r-', linewidth=2.5, label='Trend Line')

    # Correlation
    r = df[feature].corr(df['US_CPI_Inflation_Rate'])
    ax.text(0.05, 0.95, f'Correlation: {r:.3f}', transform=ax.transAxes,
            fontsize=11, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

    ax.set_xlabel(f'{label} Price', fontweight='bold')
    ax.set_ylabel('Inflation Rate (%)', fontweight='bold')
    ax.set_title(f'{label} vs Inflation', fontweight='bold', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.legend()

plt.suptitle('Commodity Prices vs Inflation - Scatter Analysis', fontweight='bold', fontsize=16, y=1.00)
plt.tight_layout()
plt.savefig('outputs/graphs/03_scatter_plots.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 03_scatter_plots.png")

# ============================================================================
# 4. BOX PLOTS by Decade
# ============================================================================
print("[4/10] Box Plots by Decade...")
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
decades = sorted(df['Decade'].unique())
decade_labels = [f"{int(d)}s" for d in decades]

data_oil = [df[df['Decade']==d]['Oil_Price_USD_bbl'].values for d in decades]
bp = axes[0,0].boxplot(data_oil, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightblue')
axes[0,0].set_title('Oil Price Distribution by Decade', fontweight='bold', fontsize=12)
axes[0,0].set_ylabel('USD/barrel')
axes[0,0].grid(True, alpha=0.3, axis='y')

data_copper = [df[df['Decade']==d]['Copper_Price_USD_mt'].values for d in decades]
bp = axes[0,1].boxplot(data_copper, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightsalmon')
axes[0,1].set_title('Copper Price Distribution by Decade', fontweight='bold', fontsize=12)
axes[0,1].set_ylabel('USD/mt')
axes[0,1].grid(True, alpha=0.3, axis='y')

data_gold = [df[df['Decade']==d]['Gold_Price_USD_oz'].values for d in decades]
bp = axes[1,0].boxplot(data_gold, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('khaki')
axes[1,0].set_title('Gold Price Distribution by Decade', fontweight='bold', fontsize=12)
axes[1,0].set_ylabel('USD/oz')
axes[1,0].grid(True, alpha=0.3, axis='y')

data_inflation = [df[df['Decade']==d]['US_CPI_Inflation_Rate'].values for d in decades]
bp = axes[1,1].boxplot(data_inflation, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightcoral')
axes[1,1].set_title('Inflation Distribution by Decade', fontweight='bold', fontsize=12)
axes[1,1].set_ylabel('Inflation (%)')
axes[1,1].axhline(2, color='green', linestyle='--', alpha=0.5, label='2% Target')
axes[1,1].legend()
axes[1,1].grid(True, alpha=0.3, axis='y')

plt.suptitle('Commodity & Inflation Distributions by Decade', fontweight='bold', fontsize=16, y=0.995)
plt.tight_layout()
plt.savefig('outputs/graphs/04_boxplots_decade.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 04_boxplots_decade.png")

# ============================================================================
# 5. BAR PLOT - Average by Decade
# ============================================================================
print("[5/10] Bar Plot - Decade Averages...")
decade_avg = df.groupby('Decade')[features + ['US_CPI_Inflation_Rate']].mean()

fig, axes = plt.subplots(2, 3, figsize=(18, 10))

axes[0,0].bar(decade_avg.index, decade_avg['Oil_Price_USD_bbl'], color='steelblue', alpha=0.7, edgecolor='black')
axes[0,0].set_title('Average Oil Price by Decade', fontweight='bold')
axes[0,0].set_ylabel('USD/barrel')
axes[0,0].set_xlabel('Decade')
axes[0,0].grid(True, alpha=0.3, axis='y')

axes[0,1].bar(decade_avg.index, decade_avg['Copper_Price_USD_mt'], color='orange', alpha=0.7, edgecolor='black')
axes[0,1].set_title('Average Copper Price by Decade', fontweight='bold')
axes[0,1].set_ylabel('USD/mt')
axes[0,1].set_xlabel('Decade')
axes[0,1].grid(True, alpha=0.3, axis='y')

axes[0,2].bar(decade_avg.index, decade_avg['Gold_Price_USD_oz'], color='gold', alpha=0.7, edgecolor='black')
axes[0,2].set_title('Average Gold Price by Decade', fontweight='bold')
axes[0,2].set_ylabel('USD/oz')
axes[0,2].set_xlabel('Decade')
axes[0,2].grid(True, alpha=0.3, axis='y')

axes[1,0].bar(decade_avg.index, decade_avg['Sugar_Price_USD_mt'], color='brown', alpha=0.7, edgecolor='black')
axes[1,0].set_title('Average Sugar Price by Decade', fontweight='bold')
axes[1,0].set_ylabel('USD/mt')
axes[1,0].set_xlabel('Decade')
axes[1,0].grid(True, alpha=0.3, axis='y')

axes[1,1].bar(decade_avg.index, decade_avg['US_CPI_Inflation_Rate'], color='red', alpha=0.7, edgecolor='black')
axes[1,1].set_title('Average Inflation by Decade', fontweight='bold')
axes[1,1].set_ylabel('Inflation (%)')
axes[1,1].set_xlabel('Decade')
axes[1,1].axhline(2, color='green', linestyle='--', linewidth=2, label='2% Target')
axes[1,1].legend()
axes[1,1].grid(True, alpha=0.3, axis='y')

fig.delaxes(axes[1,2])

plt.suptitle('Average Commodity Prices & Inflation by Decade', fontweight='bold', fontsize=16, y=0.995)
plt.tight_layout()
plt.savefig('outputs/graphs/05_barplot_decade_avg.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 05_barplot_decade_avg.png")

# ============================================================================
# 6. HISTOGRAM - Distribution Analysis
# ============================================================================
print("[6/10] Histograms - Price Distributions...")
fig, axes = plt.subplots(2, 3, figsize=(18, 10))

axes[0,0].hist(df['Oil_Price_USD_bbl'], bins=50, color='steelblue', alpha=0.7, edgecolor='black')
axes[0,0].set_title('Oil Price Distribution', fontweight='bold')
axes[0,0].set_xlabel('USD/barrel')
axes[0,0].set_ylabel('Frequency')
axes[0,0].axvline(df['Oil_Price_USD_bbl'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Oil_Price_USD_bbl"].mean():.1f}')
axes[0,0].legend()

axes[0,1].hist(df['Copper_Price_USD_mt'], bins=50, color='orange', alpha=0.7, edgecolor='black')
axes[0,1].set_title('Copper Price Distribution', fontweight='bold')
axes[0,1].set_xlabel('USD/mt')
axes[0,1].set_ylabel('Frequency')
axes[0,1].axvline(df['Copper_Price_USD_mt'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Copper_Price_USD_mt"].mean():.0f}')
axes[0,1].legend()

axes[0,2].hist(df['Gold_Price_USD_oz'], bins=50, color='gold', alpha=0.7, edgecolor='black')
axes[0,2].set_title('Gold Price Distribution', fontweight='bold')
axes[0,2].set_xlabel('USD/oz')
axes[0,2].set_ylabel('Frequency')
axes[0,2].axvline(df['Gold_Price_USD_oz'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Gold_Price_USD_oz"].mean():.0f}')
axes[0,2].legend()

axes[1,0].hist(df['Sugar_Price_USD_mt'], bins=50, color='brown', alpha=0.7, edgecolor='black')
axes[1,0].set_title('Sugar Price Distribution', fontweight='bold')
axes[1,0].set_xlabel('USD/mt')
axes[1,0].set_ylabel('Frequency')
axes[1,0].axvline(df['Sugar_Price_USD_mt'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["Sugar_Price_USD_mt"].mean():.2f}')
axes[1,0].legend()

axes[1,1].hist(df['US_CPI_Inflation_Rate'], bins=50, color='red', alpha=0.7, edgecolor='black')
axes[1,1].set_title('Inflation Rate Distribution', fontweight='bold')
axes[1,1].set_xlabel('Inflation (%)')
axes[1,1].set_ylabel('Frequency')
axes[1,1].axvline(df['US_CPI_Inflation_Rate'].mean(), color='darkred', linestyle='--', linewidth=2, label=f'Mean: {df["US_CPI_Inflation_Rate"].mean():.2f}%')
axes[1,1].axvline(2, color='green', linestyle='--', linewidth=2, label='2% Target')
axes[1,1].legend()

fig.delaxes(axes[1,2])

plt.suptitle('Distribution Analysis - Commodities & Inflation', fontweight='bold', fontsize=16, y=0.995)
plt.tight_layout()
plt.savefig('outputs/graphs/06_histograms.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 06_histograms.png")

# ============================================================================
# 7. VIOLIN PLOTS by Era
# ============================================================================
print("[7/10] Violin Plots by Era...")
df['Era'] = 'Other'
df.loc[df['Year'].between(1960, 1985), 'Era'] = '1960-1985 (Cold War)'
df.loc[df['Year'].between(1986, 2007), 'Era'] = '1986-2007 (Pre-Crisis)'
df.loc[df['Year'].between(2008, 2019), 'Era'] = '2008-2019 (Recovery)'
df.loc[df['Year'].between(2020, 2025), 'Era'] = '2020-2025 (COVID+)'

fig, axes = plt.subplots(2, 2, figsize=(16, 12))

sns.violinplot(data=df, x='Era', y='Oil_Price_USD_bbl', ax=axes[0,0], palette='Set2')
axes[0,0].set_title('Oil Prices by Historical Era', fontweight='bold', fontsize=12)
axes[0,0].set_ylabel('USD/barrel')
axes[0,0].set_xlabel('')
axes[0,0].tick_params(axis='x', rotation=15)

sns.violinplot(data=df, x='Era', y='Copper_Price_USD_mt', ax=axes[0,1], palette='Set2')
axes[0,1].set_title('Copper Prices by Historical Era', fontweight='bold', fontsize=12)
axes[0,1].set_ylabel('USD/mt')
axes[0,1].set_xlabel('')
axes[0,1].tick_params(axis='x', rotation=15)

sns.violinplot(data=df, x='Era', y='Gold_Price_USD_oz', ax=axes[1,0], palette='Set2')
axes[1,0].set_title('Gold Prices by Historical Era', fontweight='bold', fontsize=12)
axes[1,0].set_ylabel('USD/oz')
axes[1,0].set_xlabel('')
axes[1,0].tick_params(axis='x', rotation=15)

sns.violinplot(data=df, x='Era', y='US_CPI_Inflation_Rate', ax=axes[1,1], palette='Set2')
axes[1,1].set_title('Inflation by Historical Era', fontweight='bold', fontsize=12)
axes[1,1].set_ylabel('Inflation (%)')
axes[1,1].set_xlabel('')
axes[1,1].axhline(2, color='green', linestyle='--', alpha=0.6, label='2% Target')
axes[1,1].legend()
axes[1,1].tick_params(axis='x', rotation=15)

plt.suptitle('Historical Era Comparison - Violin Plots', fontweight='bold', fontsize=16, y=0.995)
plt.tight_layout()
plt.savefig('outputs/graphs/07_violin_plots_era.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 07_violin_plots_era.png")

# ============================================================================
# 8. MULTI-LINE PLOT - All Commodities Normalized
# ============================================================================
print("[8/10] Multi-line Plot - Normalized Prices...")
# Normalize to 100 in 1970
base_year = 1970
base_row = df[df['Year'] == base_year].iloc[0]

df['Oil_Norm'] = (df['Oil_Price_USD_bbl'] / base_row['Oil_Price_USD_bbl']) * 100
df['Copper_Norm'] = (df['Copper_Price_USD_mt'] / base_row['Copper_Price_USD_mt']) * 100
df['Gold_Norm'] = (df['Gold_Price_USD_oz'] / base_row['Gold_Price_USD_oz']) * 100
df['Sugar_Norm'] = (df['Sugar_Price_USD_mt'] / base_row['Sugar_Price_USD_mt']) * 100

fig, ax = plt.subplots(figsize=(16, 8))
ax.plot(df['Date'], df['Oil_Norm'], label='Oil', linewidth=2)
ax.plot(df['Date'], df['Copper_Norm'], label='Copper', linewidth=2)
ax.plot(df['Date'], df['Gold_Norm'], label='Gold', linewidth=2)
ax.plot(df['Date'], df['Sugar_Norm'], label='Sugar', linewidth=2)
ax.axhline(100, color='black', linestyle='--', alpha=0.5, linewidth=1)
ax.set_title(f'Commodity Price Index (Base Year = {base_year})', fontweight='bold', fontsize=14)
ax.set_ylabel('Index (1970 = 100)', fontweight='bold')
ax.set_xlabel('Year', fontweight='bold')
ax.legend(loc='upper left', fontsize=12)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/08_multiline_normalized.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 08_multiline_normalized.png")

# ============================================================================
# 9. AREA PLOT - Inflation Over Time
# ============================================================================
print("[9/10] Area Plot - Inflation Zones...")
fig, ax = plt.subplots(figsize=(16, 8))
ax.fill_between(df['Date'], 0, df['US_CPI_Inflation_Rate'], 
                 where=(df['US_CPI_Inflation_Rate'] >= 0), 
                 color='lightcoral', alpha=0.6, label='Positive Inflation')
ax.fill_between(df['Date'], 0, df['US_CPI_Inflation_Rate'], 
                 where=(df['US_CPI_Inflation_Rate'] < 0), 
                 color='lightblue', alpha=0.6, label='Deflation')
ax.plot(df['Date'], df['US_CPI_Inflation_Rate'], color='darkred', linewidth=1.5, label='Inflation Rate')
ax.axhline(2, color='green', linestyle='--', linewidth=2, label='2% Target')
ax.axhline(0, color='black', linestyle='-', linewidth=1, alpha=0.5)
ax.set_title('US Inflation Over Time (1960-2025)', fontweight='bold', fontsize=14)
ax.set_ylabel('Inflation Rate (%)', fontweight='bold')
ax.set_xlabel('Year', fontweight='bold')
ax.legend(loc='upper right', fontsize=11)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/09_area_plot_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 09_area_plot_inflation.png")

# ============================================================================
# 10. PAIR PLOT - Relationships Matrix
# ============================================================================
print("[10/10] Pair Plot - Full Relationship Matrix...")
plot_data = df[['Oil_Price_USD_bbl', 'Copper_Price_USD_mt', 'Gold_Price_USD_oz', 
                'Sugar_Price_USD_mt', 'US_CPI_Inflation_Rate']].copy()
plot_data.columns = ['Oil', 'Copper', 'Gold', 'Sugar', 'Inflation']

pair_plot = sns.pairplot(plot_data, diag_kind='kde', plot_kws={'alpha': 0.6, 's': 10}, height=2.5)
pair_plot.fig.suptitle('Pairwise Relationships - All Variables', fontweight='bold', fontsize=14, y=1.00)
plt.tight_layout()
plt.savefig('outputs/graphs/10_pairplot_full.png', dpi=300, bbox_inches='tight')
plt.close()
print("  DONE: 10_pairplot_full.png")

print("\n" + "="*80)
print("SUCCESS: Created 10 comprehensive visualizations!")
print("="*80)
print("\nAll graphs saved in: outputs/graphs/")
print("\nGraph List:")
print("  01_timeseries.png - Time series for all variables")
print("  02_correlation_heatmap.png - Correlation matrix")
print("  03_scatter_plots.png - Scatter with regression lines")
print("  04_boxplots_decade.png - Box plots by decade")
print("  05_barplot_decade_avg.png - Average prices by decade")
print("  06_histograms.png - Distribution histograms")
print("  07_violin_plots_era.png - Violin plots by era")
print("  08_multiline_normalized.png - Normalized price indices")
print("  09_area_plot_inflation.png - Inflation area plot")
print("  10_pairplot_full.png - Pairwise relationship matrix")
