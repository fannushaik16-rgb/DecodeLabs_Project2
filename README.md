# DecodeLabs — Data Analytics Project 2
## Exploratory Data Analysis (EDA)
**Batch: 2026 | Powered by DecodeLabs**

---

## Overview
Performed a full Exploratory Data Analysis (EDA) on an e-commerce orders 
dataset (1,200 rows, 14 columns) to uncover hidden patterns, trends, 
outliers, and correlations using Python and Pandas.

---

## Problem Statement
What are the key revenue trends, top-performing products, order patterns, 
and anomalies in this e-commerce dataset?

---

## Dataset
| Column | Description |
|--------|-------------|
| OrderID | Unique order identifier |
| Date | Order date (2023–2025) |
| CustomerID | Unique customer identifier |
| Product | Product category |
| Quantity | Units ordered |
| UnitPrice | Price per unit |
| TotalPrice | Final order value |
| OrderStatus | Delivered / Shipped / Cancelled / Returned / Pending |
| PaymentMethod | Online / Credit Card / Debit Card / Cash / Gift Card |
| CouponCode | Discount coupon used |
| ReferralSource | How customer found the store |

---

## Methodology
1. Loaded and inspected the dataset using Pandas
2. Calculated descriptive statistics — mean, median, min, max, std
3. Identified revenue trends over time using line charts
4. Detected outliers using the IQR method
5. Analyzed correlations between numeric variables using a heatmap

---

## Key Findings

| Finding | Value |
|---------|-------|
| Total Orders | 1,200 |
| Total Revenue | Rs. 1,264,761.96 |
| Mean Order Value | Rs. 1,053.97 |
| Median Order Value | Rs. 823.62 |
| Top Product | Chair |
| Top Payment Method | Online |
| Cancellation Rate | 20.8% |
| High-Value Outliers | 8 orders |

### Insights
- Right-skewed revenue — Mean (1053) > Median (823) means a few 
  high-value orders are pulling the average up
- Chair is the top revenue product — highest total sales value
- 20.8% cancellation rate is high — needs business attention
- Online payment dominates — majority of customers prefer digital payments
- 8 outlier orders — these are VIP/high-value customers, not errors

---

## Visualizations
| Chart | Description |
|-------|-------------|
| `chart_revenue.png` | Monthly revenue trend over time |
| `chart_products.png` | Revenue breakdown by product |
| `chart_status.png` | Order status distribution |
| `chart_outliers.png` | TotalPrice boxplot showing outliers |
| `chart_heatmap.png` | Correlation heatmap of numeric columns |

---

## Recommendations
1. Investigate the 20.8% cancellation rate — identify root causes
2. Focus marketing on Chair and high-value products
3. Promote Online payment as the preferred method
4. Target the 8 high-value outlier customers for VIP loyalty programs
5. Analyze seasonal trends to plan inventory during peak months

---

## Tools Used
- Python 3
- Pandas
- Matplotlib
- Seaborn
- VS Code

## Files
- `eda.py` — EDA Python script
- `Dataset_for_Data_Analytics.xlsx` — Raw dataset
- `chart_revenue.png` — Monthly revenue chart
- `chart_products.png` — Product revenue chart
- `chart_status.png` — Order status chart
- `chart_outliers.png` — Outlier boxplot
- `chart_heatmap.png` — Correlation heatmap

---
**Internship:** DecodeLabs | Data Analytics Track  
**Project:** 2 — Exploratory Data Analysis (EDA)  
**Batch:** 2026