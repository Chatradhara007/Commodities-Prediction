#!/usr/bin/env python3
"""
Complete Individual Visualization Script
EVERY graph type separated - including violin and pairwise plots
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
print("CREATING COMPLETELY INDIVIDUAL VISUALIZATIONS")
print("="*80)

features = ['Oil_Price_USD_bbl', 'Copper_Price_USD_mt', 'Gold_Price_USD_oz', 'Sugar_Price_USD_mt']
labels = ['Oil', 'Copper', 'Gold', 'Sugar']
colors = ['steelblue', 'orange', 'gold', 'brown']

graph_count = 0

# ============================================================================
# 1. TIME SERIES - INDIVIDUAL FILES
# ============================================================================
print("\n[1] Individual Time Series Plots...")

# Oil
graph_count += 1
plt.figure(figsize=(14, 6))
plt.plot(df['Date'], df['Oil_Price_USD_bbl'], 'b-', linewidth=1.2)
plt.title('Oil Prices Over Time (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/barrel', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/01a_timeseries_oil.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 01a_timeseries_oil.png")

# Copper
graph_count += 1
plt.figure(figsize=(14, 6))
plt.plot(df['Date'], df['Copper_Price_USD_mt'], color='orange', linewidth=1.2)
plt.title('Copper Prices Over Time (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/01b_timeseries_copper.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 01b_timeseries_copper.png")

# Gold
graph_count += 1
plt.figure(figsize=(14, 6))
plt.plot(df['Date'], df['Gold_Price_USD_oz'], color='gold', linewidth=1.2)
plt.title('Gold Prices Over Time (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/oz', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/01c_timeseries_gold.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 01c_timeseries_gold.png")

# Sugar
graph_count += 1
plt.figure(figsize=(14, 6))
plt.plot(df['Date'], df['Sugar_Price_USD_mt'], color='brown', linewidth=1.2)
plt.title('Sugar Prices Over Time (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/01d_timeseries_sugar.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 01d_timeseries_sugar.png")

# Inflation
graph_count += 1
plt.figure(figsize=(14, 6))
plt.plot(df['Date'], df['US_CPI_Inflation_Rate'], 'r-', linewidth=1.2)
plt.axhline(2, color='green', linestyle='--', alpha=0.6, linewidth=2, label='2% Target')
plt.axhline(0, color='black', linestyle='-', alpha=0.3, linewidth=1)
plt.title('US CPI Inflation Rate Over Time (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('Inflation (%)', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/01e_timeseries_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 01e_timeseries_inflation.png")

# ============================================================================
# 2. CORRELATION HEATMAP
# ============================================================================
print("\n[2] Correlation Heatmap...")
graph_count += 1
cols = features + ['US_CPI_Inflation_Rate']
corr_labels = ['Oil', 'Copper', 'Gold', 'Sugar', 'Inflation']
corr = df[cols].corr()
corr.index = corr_labels
corr.columns = corr_labels

plt.figure(figsize=(10, 8))
sns.heatmap(corr, annot=True, fmt='.3f', cmap='RdYlBu_r', center=0,
            square=True, linewidths=2, cbar_kws={"shrink": 0.8})
plt.title('Correlation Matrix: Commodities vs Inflation', fontweight='bold', fontsize=14, pad=20)
plt.tight_layout()
plt.savefig('outputs/graphs/02_correlation_heatmap.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 02_correlation_heatmap.png")

# ============================================================================
# 3. SCATTER PLOTS - INDIVIDUAL FILES
# ============================================================================
print("\n[3] Individual Scatter Plots...")

for feature, label, color in zip(features, labels, colors):
    graph_count += 1
    plt.figure(figsize=(10, 8))
    plt.scatter(df[feature], df['US_CPI_Inflation_Rate'], alpha=0.5, s=15, color=color)

    z = np.polyfit(df[feature], df['US_CPI_Inflation_Rate'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(df[feature].min(), df[feature].max(), 100)
    plt.plot(x_line, p(x_line), 'r-', linewidth=3, label='Trend Line')

    r = df[feature].corr(df['US_CPI_Inflation_Rate'])
    plt.text(0.05, 0.95, f'Correlation: {r:.3f}', transform=plt.gca().transAxes,
            fontsize=12, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9))

    plt.xlabel(f'{label} Price', fontweight='bold', fontsize=12)
    plt.ylabel('Inflation Rate (%)', fontweight='bold', fontsize=12)
    plt.title(f'{label} vs Inflation - Scatter Plot', fontweight='bold', fontsize=14)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'outputs/graphs/03{chr(97+labels.index(label))}_scatter_{label.lower()}.png', 
                dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  [{graph_count}] 03{chr(97+labels.index(label))}_scatter_{label.lower()}.png")

# ============================================================================
# 4. BOX PLOTS - INDIVIDUAL FILES
# ============================================================================
print("\n[4] Individual Box Plots by Decade...")

decades = sorted(df['Decade'].unique())
decade_labels = [f"{int(d)}s" for d in decades]

# Oil
graph_count += 1
plt.figure(figsize=(12, 7))
data_oil = [df[df['Decade']==d]['Oil_Price_USD_bbl'].values for d in decades]
bp = plt.boxplot(data_oil, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightblue')
plt.title('Oil Price Distribution by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/barrel', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/04a_boxplot_oil.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 04a_boxplot_oil.png")

# Copper
graph_count += 1
plt.figure(figsize=(12, 7))
data_copper = [df[df['Decade']==d]['Copper_Price_USD_mt'].values for d in decades]
bp = plt.boxplot(data_copper, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightsalmon')
plt.title('Copper Price Distribution by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/04b_boxplot_copper.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 04b_boxplot_copper.png")

# Gold
graph_count += 1
plt.figure(figsize=(12, 7))
data_gold = [df[df['Decade']==d]['Gold_Price_USD_oz'].values for d in decades]
bp = plt.boxplot(data_gold, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('khaki')
plt.title('Gold Price Distribution by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/oz', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/04c_boxplot_gold.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 04c_boxplot_gold.png")

# Sugar
graph_count += 1
plt.figure(figsize=(12, 7))
data_sugar = [df[df['Decade']==d]['Sugar_Price_USD_mt'].values for d in decades]
bp = plt.boxplot(data_sugar, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightgreen')
plt.title('Sugar Price Distribution by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/04d_boxplot_sugar.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 04d_boxplot_sugar.png")

# Inflation
graph_count += 1
plt.figure(figsize=(12, 7))
data_inflation = [df[df['Decade']==d]['US_CPI_Inflation_Rate'].values for d in decades]
bp = plt.boxplot(data_inflation, labels=decade_labels, patch_artist=True)
for patch in bp['boxes']:
    patch.set_facecolor('lightcoral')
plt.axhline(2, color='green', linestyle='--', alpha=0.6, linewidth=2, label='2% Target')
plt.title('Inflation Distribution by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('Inflation (%)', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/04e_boxplot_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 04e_boxplot_inflation.png")

# ============================================================================
# 5. BAR PLOTS - INDIVIDUAL FILES
# ============================================================================
print("\n[5] Individual Bar Plots by Decade...")
decade_avg = df.groupby('Decade')[features + ['US_CPI_Inflation_Rate']].mean()

# Oil
graph_count += 1
plt.figure(figsize=(12, 7))
plt.bar(decade_avg.index, decade_avg['Oil_Price_USD_bbl'], color='steelblue', alpha=0.7, edgecolor='black', width=8)
plt.title('Average Oil Price by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/barrel', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/05a_bar_oil.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 05a_bar_oil.png")

# Copper
graph_count += 1
plt.figure(figsize=(12, 7))
plt.bar(decade_avg.index, decade_avg['Copper_Price_USD_mt'], color='orange', alpha=0.7, edgecolor='black', width=8)
plt.title('Average Copper Price by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/05b_bar_copper.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 05b_bar_copper.png")

# Gold
graph_count += 1
plt.figure(figsize=(12, 7))
plt.bar(decade_avg.index, decade_avg['Gold_Price_USD_oz'], color='gold', alpha=0.7, edgecolor='black', width=8)
plt.title('Average Gold Price by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/oz', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/05c_bar_gold.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 05c_bar_gold.png")

# Sugar
graph_count += 1
plt.figure(figsize=(12, 7))
plt.bar(decade_avg.index, decade_avg['Sugar_Price_USD_mt'], color='brown', alpha=0.7, edgecolor='black', width=8)
plt.title('Average Sugar Price by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/05d_bar_sugar.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 05d_bar_sugar.png")

# Inflation
graph_count += 1
plt.figure(figsize=(12, 7))
plt.bar(decade_avg.index, decade_avg['US_CPI_Inflation_Rate'], color='red', alpha=0.7, edgecolor='black', width=8)
plt.axhline(2, color='green', linestyle='--', linewidth=2.5, label='2% Target', alpha=0.8)
plt.title('Average Inflation Rate by Decade (1960-2025)', fontweight='bold', fontsize=14)
plt.ylabel('Inflation (%)', fontweight='bold', fontsize=12)
plt.xlabel('Decade', fontweight='bold', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/05e_bar_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 05e_bar_inflation.png")

# ============================================================================
# 6. HISTOGRAMS - INDIVIDUAL FILES
# ============================================================================
print("\n[6] Individual Histograms...")

# Oil
graph_count += 1
plt.figure(figsize=(10, 7))
plt.hist(df['Oil_Price_USD_bbl'], bins=50, color='steelblue', alpha=0.7, edgecolor='black')
plt.axvline(df['Oil_Price_USD_bbl'].mean(), color='red', linestyle='--', linewidth=2.5, 
            label=f'Mean: ${df["Oil_Price_USD_bbl"].mean():.1f}')
plt.title('Oil Price Distribution (1960-2025)', fontweight='bold', fontsize=14)
plt.xlabel('USD/barrel', fontweight='bold', fontsize=12)
plt.ylabel('Frequency', fontweight='bold', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/06a_histogram_oil.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 06a_histogram_oil.png")

# Copper
graph_count += 1
plt.figure(figsize=(10, 7))
plt.hist(df['Copper_Price_USD_mt'], bins=50, color='orange', alpha=0.7, edgecolor='black')
plt.axvline(df['Copper_Price_USD_mt'].mean(), color='red', linestyle='--', linewidth=2.5, 
            label=f'Mean: ${df["Copper_Price_USD_mt"].mean():.0f}')
plt.title('Copper Price Distribution (1960-2025)', fontweight='bold', fontsize=14)
plt.xlabel('USD/mt', fontweight='bold', fontsize=12)
plt.ylabel('Frequency', fontweight='bold', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/06b_histogram_copper.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 06b_histogram_copper.png")

# Gold
graph_count += 1
plt.figure(figsize=(10, 7))
plt.hist(df['Gold_Price_USD_oz'], bins=50, color='gold', alpha=0.7, edgecolor='black')
plt.axvline(df['Gold_Price_USD_oz'].mean(), color='red', linestyle='--', linewidth=2.5, 
            label=f'Mean: ${df["Gold_Price_USD_oz"].mean():.0f}')
plt.title('Gold Price Distribution (1960-2025)', fontweight='bold', fontsize=14)
plt.xlabel('USD/oz', fontweight='bold', fontsize=12)
plt.ylabel('Frequency', fontweight='bold', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/06c_histogram_gold.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 06c_histogram_gold.png")

# Sugar
graph_count += 1
plt.figure(figsize=(10, 7))
plt.hist(df['Sugar_Price_USD_mt'], bins=50, color='brown', alpha=0.7, edgecolor='black')
plt.axvline(df['Sugar_Price_USD_mt'].mean(), color='red', linestyle='--', linewidth=2.5, 
            label=f'Mean: ${df["Sugar_Price_USD_mt"].mean():.2f}')
plt.title('Sugar Price Distribution (1960-2025)', fontweight='bold', fontsize=14)
plt.xlabel('USD/mt', fontweight='bold', fontsize=12)
plt.ylabel('Frequency', fontweight='bold', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/06d_histogram_sugar.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 06d_histogram_sugar.png")

# Inflation
graph_count += 1
plt.figure(figsize=(10, 7))
plt.hist(df['US_CPI_Inflation_Rate'], bins=50, color='red', alpha=0.7, edgecolor='black')
plt.axvline(df['US_CPI_Inflation_Rate'].mean(), color='darkred', linestyle='--', linewidth=2.5, 
            label=f'Mean: {df["US_CPI_Inflation_Rate"].mean():.2f}%')
plt.axvline(2, color='green', linestyle='--', linewidth=2.5, label='2% Target')
plt.title('Inflation Rate Distribution (1960-2025)', fontweight='bold', fontsize=14)
plt.xlabel('Inflation (%)', fontweight='bold', fontsize=12)
plt.ylabel('Frequency', fontweight='bold', fontsize=12)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/06e_histogram_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 06e_histogram_inflation.png")

# ============================================================================
# 7. VIOLIN PLOTS - INDIVIDUAL FILES BY ERA
# ============================================================================
print("\n[7] Individual Violin Plots by Era...")

df['Era'] = 'Other'
df.loc[df['Year'].between(1960, 1985), 'Era'] = '1960-1985\n(Cold War)'
df.loc[df['Year'].between(1986, 2007), 'Era'] = '1986-2007\n(Pre-Crisis)'
df.loc[df['Year'].between(2008, 2019), 'Era'] = '2008-2019\n(Recovery)'
df.loc[df['Year'].between(2020, 2025), 'Era'] = '2020-2025\n(COVID+)'

# Oil violin
graph_count += 1
plt.figure(figsize=(12, 7))
sns.violinplot(data=df, x='Era', y='Oil_Price_USD_bbl', palette='Set2')
plt.title('Oil Prices by Historical Era', fontweight='bold', fontsize=14)
plt.ylabel('USD/barrel', fontweight='bold', fontsize=12)
plt.xlabel('Historical Era', fontweight='bold', fontsize=12)
plt.xticks(rotation=0)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/07a_violin_oil.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 07a_violin_oil.png")

# Copper violin
graph_count += 1
plt.figure(figsize=(12, 7))
sns.violinplot(data=df, x='Era', y='Copper_Price_USD_mt', palette='Set2')
plt.title('Copper Prices by Historical Era', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Historical Era', fontweight='bold', fontsize=12)
plt.xticks(rotation=0)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/07b_violin_copper.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 07b_violin_copper.png")

# Gold violin
graph_count += 1
plt.figure(figsize=(12, 7))
sns.violinplot(data=df, x='Era', y='Gold_Price_USD_oz', palette='Set2')
plt.title('Gold Prices by Historical Era', fontweight='bold', fontsize=14)
plt.ylabel('USD/oz', fontweight='bold', fontsize=12)
plt.xlabel('Historical Era', fontweight='bold', fontsize=12)
plt.xticks(rotation=0)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/07c_violin_gold.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 07c_violin_gold.png")

# Sugar violin
graph_count += 1
plt.figure(figsize=(12, 7))
sns.violinplot(data=df, x='Era', y='Sugar_Price_USD_mt', palette='Set2')
plt.title('Sugar Prices by Historical Era', fontweight='bold', fontsize=14)
plt.ylabel('USD/mt', fontweight='bold', fontsize=12)
plt.xlabel('Historical Era', fontweight='bold', fontsize=12)
plt.xticks(rotation=0)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/07d_violin_sugar.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 07d_violin_sugar.png")

# Inflation violin
graph_count += 1
plt.figure(figsize=(12, 7))
sns.violinplot(data=df, x='Era', y='US_CPI_Inflation_Rate', palette='Set2')
plt.axhline(2, color='green', linestyle='--', alpha=0.6, linewidth=2, label='2% Target')
plt.title('Inflation by Historical Era', fontweight='bold', fontsize=14)
plt.ylabel('Inflation (%)', fontweight='bold', fontsize=12)
plt.xlabel('Historical Era', fontweight='bold', fontsize=12)
plt.xticks(rotation=0)
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('outputs/graphs/07e_violin_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 07e_violin_inflation.png")

# ============================================================================
# 8. PAIRWISE PLOTS - INDIVIDUAL FILES
# ============================================================================
print("\n[8] Individual Pairwise Relationship Plots...")

plot_data = df[['Oil_Price_USD_bbl', 'Copper_Price_USD_mt', 'Gold_Price_USD_oz',
                'Sugar_Price_USD_mt', 'US_CPI_Inflation_Rate']].copy()
plot_data.columns = ['Oil', 'Copper', 'Gold', 'Sugar', 'Inflation']

# Oil vs all others
graph_count += 1
fig, axes = plt.subplots(1, 4, figsize=(18, 5))
for i, (col, ax) in enumerate(zip(['Copper', 'Gold', 'Sugar', 'Inflation'], axes)):
    ax.scatter(plot_data['Oil'], plot_data[col], alpha=0.5, s=10)
    ax.set_xlabel('Oil', fontweight='bold')
    ax.set_ylabel(col, fontweight='bold')
    ax.set_title(f'Oil vs {col}', fontweight='bold')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/08a_pairwise_oil.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 08a_pairwise_oil.png")

# Copper vs all others
graph_count += 1
fig, axes = plt.subplots(1, 4, figsize=(18, 5))
for i, (col, ax) in enumerate(zip(['Oil', 'Gold', 'Sugar', 'Inflation'], axes)):
    ax.scatter(plot_data['Copper'], plot_data[col], alpha=0.5, s=10)
    ax.set_xlabel('Copper', fontweight='bold')
    ax.set_ylabel(col, fontweight='bold')
    ax.set_title(f'Copper vs {col}', fontweight='bold')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/08b_pairwise_copper.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 08b_pairwise_copper.png")

# Gold vs all others
graph_count += 1
fig, axes = plt.subplots(1, 4, figsize=(18, 5))
for i, (col, ax) in enumerate(zip(['Oil', 'Copper', 'Sugar', 'Inflation'], axes)):
    ax.scatter(plot_data['Gold'], plot_data[col], alpha=0.5, s=10)
    ax.set_xlabel('Gold', fontweight='bold')
    ax.set_ylabel(col, fontweight='bold')
    ax.set_title(f'Gold vs {col}', fontweight='bold')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/08c_pairwise_gold.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 08c_pairwise_gold.png")

# Sugar vs all others
graph_count += 1
fig, axes = plt.subplots(1, 4, figsize=(18, 5))
for i, (col, ax) in enumerate(zip(['Oil', 'Copper', 'Gold', 'Inflation'], axes)):
    ax.scatter(plot_data['Sugar'], plot_data[col], alpha=0.5, s=10)
    ax.set_xlabel('Sugar', fontweight='bold')
    ax.set_ylabel(col, fontweight='bold')
    ax.set_title(f'Sugar vs {col}', fontweight='bold')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/08d_pairwise_sugar.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 08d_pairwise_sugar.png")

# Inflation vs all commodities
graph_count += 1
fig, axes = plt.subplots(1, 4, figsize=(18, 5))
for i, (col, ax) in enumerate(zip(['Oil', 'Copper', 'Gold', 'Sugar'], axes)):
    ax.scatter(plot_data['Inflation'], plot_data[col], alpha=0.5, s=10)
    ax.set_xlabel('Inflation', fontweight='bold')
    ax.set_ylabel(col, fontweight='bold')
    ax.set_title(f'Inflation vs {col}', fontweight='bold')
    ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/08e_pairwise_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 08e_pairwise_inflation.png")

# ============================================================================
# 9. NORMALIZED COMPARISON (single file)
# ============================================================================
print("\n[9] Normalized Price Comparison...")
graph_count += 1
base_year = 1970
base_row = df[df['Year'] == base_year].iloc[0]

df['Oil_Norm'] = (df['Oil_Price_USD_bbl'] / base_row['Oil_Price_USD_bbl']) * 100
df['Copper_Norm'] = (df['Copper_Price_USD_mt'] / base_row['Copper_Price_USD_mt']) * 100
df['Gold_Norm'] = (df['Gold_Price_USD_oz'] / base_row['Gold_Price_USD_oz']) * 100
df['Sugar_Norm'] = (df['Sugar_Price_USD_mt'] / base_row['Sugar_Price_USD_mt']) * 100

plt.figure(figsize=(16, 8))
plt.plot(df['Date'], df['Oil_Norm'], label='Oil', linewidth=2.5, color='steelblue')
plt.plot(df['Date'], df['Copper_Norm'], label='Copper', linewidth=2.5, color='orange')
plt.plot(df['Date'], df['Gold_Norm'], label='Gold', linewidth=2.5, color='gold')
plt.plot(df['Date'], df['Sugar_Norm'], label='Sugar', linewidth=2.5, color='brown')
plt.axhline(100, color='black', linestyle='--', alpha=0.5, linewidth=1.5, label=f'{base_year} Baseline')
plt.title(f'Commodity Price Index (Base Year = {base_year})', fontweight='bold', fontsize=16)
plt.ylabel('Index (1970 = 100)', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.legend(loc='upper left', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/09_normalized_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 09_normalized_comparison.png")

# ============================================================================
# 10. INFLATION AREA PLOT (single file)
# ============================================================================
print("\n[10] Inflation Area Plot...")
graph_count += 1
plt.figure(figsize=(16, 8))
plt.fill_between(df['Date'], 0, df['US_CPI_Inflation_Rate'],
                 where=(df['US_CPI_Inflation_Rate'] >= 0),
                 color='lightcoral', alpha=0.6, label='Positive Inflation')
plt.fill_between(df['Date'], 0, df['US_CPI_Inflation_Rate'],
                 where=(df['US_CPI_Inflation_Rate'] < 0),
                 color='lightblue', alpha=0.6, label='Deflation')
plt.plot(df['Date'], df['US_CPI_Inflation_Rate'], color='darkred', linewidth=1.8, label='Inflation Rate')
plt.axhline(2, color='green', linestyle='--', linewidth=2.5, label='2% Target')
plt.axhline(0, color='black', linestyle='-', linewidth=1, alpha=0.5)
plt.title('US Inflation Over Time (1960-2025)', fontweight='bold', fontsize=16)
plt.ylabel('Inflation Rate (%)', fontweight='bold', fontsize=12)
plt.xlabel('Year', fontweight='bold', fontsize=12)
plt.legend(loc='upper right', fontsize=11)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('outputs/graphs/10_area_inflation.png', dpi=300, bbox_inches='tight')
plt.close()
print(f"  [{graph_count}] 10_area_inflation.png")

print("\n" + "="*80)
print(f"SUCCESS: Created {graph_count} completely individual visualizations!")
print("="*80)
print("\nAll graphs saved in: outputs/graphs/")
print("\nComplete breakdown:")
print("  Time Series (5): 01a-01e_timeseries_*.png")
print("  Correlation (1): 02_correlation_heatmap.png")
print("  Scatter Plots (4): 03a-03d_scatter_*.png")
print("  Box Plots (5): 04a-04e_boxplot_*.png")
print("  Bar Charts (5): 05a-05e_bar_*.png")
print("  Histograms (5): 06a-06e_histogram_*.png")
print("  Violin Plots (5): 07a-07e_violin_*.png")
print("  Pairwise Plots (5): 08a-08e_pairwise_*.png")
print("  Normalized Comparison (1): 09_normalized_comparison.png")
print("  Inflation Area (1): 10_area_inflation.png")
