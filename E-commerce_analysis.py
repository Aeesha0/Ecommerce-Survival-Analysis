import pandas as pd
import numpy as np
import scipy.stats as stats

# 1. Load the data
df = pd.read_csv("C:/Users/DELL/Downloads/ecommerce_sales_data.csv")

# 2. Convert Order Date to Datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# 3. Basic Audit
print("--- BASIC AUDIT ---")
print(f"Total Rows: {df.shape[0]}")
print(f"Date Range: {df['Order Date'].min()} to {df['Order Date'].max()}")
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 4. Statistical Summary for Profit & Sales
print("\n--- STATISTICAL SUMMARY ---")
print(df[['Sales', 'Profit']].describe())

# 5. Check for Outliers (Using Z-Score)
df['sales_zscore'] = np.abs(stats.zscore(df['Sales']))
outliers = df[df['sales_zscore'] > 3]
print(f"\nPotential Outliers detected: {len(outliers)}")

import scipy.stats as stats

# 1. Create Profit Margin Column
df['Profit_Margin_pct'] = (df['Profit'] / df['Sales']) * 100

# 2. Group data by Region for the test
regions = df['Region'].unique()
region_data = [df[df['Region'] == r]['Profit_Margin_pct'] for r in regions]

# 3. Perform One-Way ANOVA
f_stat, p_value = stats.f_oneway(*region_data)

print("--- REGIONAL PROFITABILITY HYPOTHESIS TEST ---")
print(f"F-Statistic: {f_stat:.4f}")
print(f"P-Value: {p_value:.4f}")

if p_value < 0.05:
    print("\nRESULT: Significant Difference Found! (Reject H0)")
    print("Action: Investigate which specific region is the leader.")
else:
    print("\nRESULT: No Significant Difference. (Fail to Reject H0)")
    print("Action: Regional performance is statistically similar; focus on other drivers.")
    
# 1. Sort by Date
df = df.sort_values(by='Order Date')

# 2. Calculate the 'Gap' between orders in days
df['Days_Since_Last_Order'] = df['Order Date'].diff().dt.days

print("--- TIME ANALYSIS ---")
print(f"Average gap between any two orders: {df['Days_Since_Last_Order'].mean():.2f} days")
print(f"Median gap between any two orders: {df['Days_Since_Last_Order'].median():.2f} days")

# 3. Look at Category performance
category_perf = df.groupby('Category')['Profit_Margin_pct'].mean().sort_values(ascending=False)
print("\n--- PROFIT MARGIN BY CATEGORY ---")
print(category_perf)

# 1. Set Date as Index
df.set_index('Order Date', inplace=True)

# 2. Resample to Monthly (M) and calculate Total Sales and Profit
monthly_data = df.resample('ME').agg({'Sales': 'sum', 'Profit': 'sum'})
monthly_data['Profit_Margin'] = (monthly_data['Profit'] / monthly_data['Sales']) * 100

print("--- MONTHLY TRENDS (Last 6 Months) ---")
print(monthly_data.tail(6))

# 3. Check for Seasonality (Is December better than average?)
december_sales = monthly_data[monthly_data.index.month == 12]['Sales'].mean()
overall_avg_sales = monthly_data['Sales'].mean()

print(f"\nAverage Monthly Sales: {overall_avg_sales:.2f}")
print(f"Average December Sales: {december_sales:.2f}")

# 1. Isolate November vs Other Months
nov_margins = monthly_data[monthly_data.index.month == 11]['Profit_Margin']
other_margins = monthly_data[monthly_data.index.month != 11]['Profit_Margin']

# 2. Perform Welch's T-Test (handles unequal variances)
t_stat_nov, p_val_nov = stats.ttest_ind(nov_margins, other_margins, equal_var=False)

print("--- NOVEMBER PROFITABILITY AUDIT ---")
print(f"November Avg Margin: {nov_margins.mean():.2f}%")
print(f"Rest of Year Avg Margin: {other_margins.mean():.2f}%")
print(f"P-Value: {p_val_nov:.4f}")

if p_val_nov < 0.05:
    print("\nRESULT: The November Dip is Statistically Significant!")
    print("Insight: High-volume discounting is hurting the bottom line.")
else:
    print("\nRESULT: The dip is not significant.")
    print("Insight: This is within the normal 'noise' of business operations.")
    
# 1. Reset the index so 'Order Date' is accessible as a column again
df_reset = df.reset_index()

# 2. Calculate the 'Lifespan' of each product
product_life = df_reset.groupby('Product Name')['Order Date'].agg(['min', 'max'])
product_life['Lifespan_Days'] = (product_life['max'] - product_life['min']).dt.days

# 3. Define 'Observed' (Censoring for Survival Analysis)
# If the last sale was more than 60 days from the end of the dataset, we consider it 'Dead' (Observed=True)
dataset_end = df_reset['Order Date'].max()
product_life['Observed'] = (dataset_end - product_life['max']).dt.days > 60

print("--- PRODUCT SURVIVAL DATA (Corrected) ---")
print(product_life[['Lifespan_Days', 'Observed']].head())

# 4. Basic Stats on Survival
avg_life = product_life['Lifespan_Days'].mean()
print(f"\nAverage Product 'Life' in Inventory: {avg_life:.2f} days")

from lifelines import KaplanMeierFitter
import matplotlib.pyplot as plt

# 1. Initialize the fitter
kmf = KaplanMeierFitter()

# 2. Fit the data
# Lifespan_Days is the 'Time', Observed is the 'Event'
kmf.fit(product_life['Lifespan_Days'], event_observed=product_life['Observed'])

# 3. Plot the Survival Function
plt.figure(figsize=(10, 6))
kmf.plot_survival_function()

plt.title('Product Survival Curve: Probability of Remaining in Catalog')
plt.xlabel('Days since Introduction')
plt.ylabel('Survival Probability')
plt.grid(True)
plt.show()

# 4. Get the "Median Survival Time"
print(f"--- SURVIVAL INSIGHT ---")
print(f"Median Survival Time: {kmf.median_survival_time_}")