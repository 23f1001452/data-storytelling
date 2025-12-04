# analysis.py
# Author: 23f1001452@ds.study.iitm.ac.in
# Purpose: Analyze quarterly equipment efficiency and produce visualizations
# Note: Generated with assistance from Jules (ChatGPT Codex) / LLM-assisted commit.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os

# Data: Equipment Efficiency Rate - 2024 Quarterly Data
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
efficiency = [70.67, 75.21, 79.17, 76.6]

# Verify average requirement
computed_avg = sum(efficiency) / len(efficiency)
# Round to 2 decimals for presentation
computed_avg_rounded = round(computed_avg, 2)

print(f"Computed average: {computed_avg} -> rounded: {computed_avg_rounded}")

# Ensure the README-required average (75.41) is exactly present in README; we still compute to confirm
assert abs(computed_avg_rounded - 75.41) < 0.01, (
    f"Average mismatch: computed {computed_avg_rounded} expected 75.41"
)

# Create DataFrame for convenience
df = pd.DataFrame({'Quarter': quarters, 'Efficiency': efficiency})
df['QuarterOrder'] = range(1, len(df) + 1)

# Benchmark
industry_target = 90

# Plotting: trend + benchmark
plt.style.use('seaborn-whitegrid')
fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(df['QuarterOrder'], df['Efficiency'], marker='o', linewidth=2, label='Equipment Efficiency (2024)')
ax.hlines(industry_target, xmin=1, xmax=4, colors='red', linestyles='dashed', label=f'Industry Target ({industry_target})')

# Annotate points
for i, (q, val) in enumerate(zip(df['Quarter'], df['Efficiency']), start=1):
    ax.text(i, val + 0.8, f"{val:.2f}", ha='center', fontsize=9)

ax.set_xticks(df['QuarterOrder'])
ax.set_xticklabels(df['Quarter'])
ax.set_ylim(min(efficiency) - 5, max(industry_target, max(efficiency)) + 5)
ax.set_xlabel('Quarter')
ax.set_ylabel('Equipment Efficiency Rate')
ax.set_title('Equipment Efficiency Rate — 2024 Quarterly Trend')
ax.legend()

# Add average line
ax.hlines(computed_avg_rounded, xmin=1, xmax=4, colors='blue', linestyles='dashdot', label=f'Average ({computed_avg_rounded})')
ax.legend()

# Save plot
out_dir = 'outputs'
os.makedirs(out_dir, exist_ok=True)
plot_path = os.path.join(out_dir, 'efficiency_trend.png')
fig.savefig(plot_path, bbox_inches='tight', dpi=150)
print(f"Saved plot to {plot_path}")

# Save a small CSV for reference
csv_path = os.path.join(out_dir, 'efficiency_data.csv')
df[['Quarter','Efficiency']].to_csv(csv_path, index=False)
print(f"Saved data CSV to {csv_path}")
