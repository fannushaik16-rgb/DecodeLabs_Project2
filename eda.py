import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── LOAD ─────────────────────────────────────────────
df = pd.read_excel('Dataset_for_Data_Analytics.xlsx')
print(f"Loaded: {df.shape}")

# ── BASIC STATS ───────────────────────────────────────
print("\n--- BASIC STATS ---")
print(df.describe().round(2))
print("\nOrders per Product:")
print(df['Product'].value_counts())
print("\nRevenue by Product:")
print(df.groupby('Product')['TotalPrice'].sum().sort_values(ascending=False))
print("\nOrder Status Breakdown:")
print(df['OrderStatus'].value_counts())
print("\nPayment Method Breakdown:")
print(df['PaymentMethod'].value_counts())

# ── TRENDS ────────────────────────────────────────────
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')

# Chart 1: Monthly Revenue Trend
monthly = df.groupby('Month')['TotalPrice'].sum()
monthly.plot(kind='line', marker='o', figsize=(12, 4), color='steelblue', title='Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Total Revenue')
plt.tight_layout()
plt.savefig('chart_revenue.png')
plt.show()

# Chart 2: Revenue by Product
df.groupby('Product')['TotalPrice'].sum().sort_values().plot(
    kind='barh', figsize=(8, 5), color='teal', title='Revenue by Product')
plt.xlabel('Total Revenue')
plt.tight_layout()
plt.savefig('chart_products.png')
plt.show()

# Chart 3: Order Status Distribution
df['OrderStatus'].value_counts().plot(
    kind='bar', figsize=(7, 4), color='coral', title='Order Status Distribution')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('chart_status.png')
plt.show()

# ── OUTLIERS ──────────────────────────────────────────
print("\n--- OUTLIER DETECTION ---")
Q1 = df['TotalPrice'].quantile(0.25)
Q3 = df['TotalPrice'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[(df['TotalPrice'] < lower) | (df['TotalPrice'] > upper)]
print(f"Lower Bound : {lower:.2f}")
print(f"Upper Bound : {upper:.2f}")
print(f"Outliers Found: {len(outliers)}")
print(outliers[['OrderID', 'Product', 'TotalPrice']].head(10))

# Chart 4: Boxplot
plt.figure(figsize=(10, 4))
sns.boxplot(x=df['TotalPrice'], color='lightblue')
plt.title('TotalPrice Distribution — Outliers Visible')
plt.tight_layout()
plt.savefig('chart_outliers.png')
plt.show()

# ── CORRELATION ───────────────────────────────────────
print("\n--- CORRELATION MATRIX ---")
cols = ['Quantity', 'UnitPrice', 'ItemsInCart', 'TotalPrice']
corr = df[cols].corr()
print(corr.round(2))

plt.figure(figsize=(6, 5))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, linewidths=0.5)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('chart_heatmap.png')
plt.show()

# ── SUMMARY ───────────────────────────────────────────
print("\n====== EDA SUMMARY REPORT ======")
print(f"Total Orders   : {len(df)}")
print(f"Total Revenue  : Rs.{df['TotalPrice'].sum():,.2f}")
print(f"Mean Order Val : Rs.{df['TotalPrice'].mean():,.2f}")
print(f"Median Order   : Rs.{df['TotalPrice'].median():,.2f}")
print(f"Top Product    : {df.groupby('Product')['TotalPrice'].sum().idxmax()}")
print(f"Top Payment    : {df['PaymentMethod'].value_counts().idxmax()}")
print(f"Cancel Rate    : {(df['OrderStatus']=='Cancelled').mean()*100:.1f}%")
print(f"Outliers       : {len(outliers)} high-value orders")
print(f"\n5 Charts saved as PNG files in your project folder!")