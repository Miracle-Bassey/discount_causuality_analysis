# Discount Causality Analysis

A causal inference project that checks if discounts actually *cause* higher sales in an e-commerce setting, or if something else is going on like traffic, holidays, and weekends.

## Overview

Discount days have way higher sales. Like 43 vs 95 units sold on average. But wait, we'd mostly think this is BECAUSE of the discount but lets find out if something else is going on.

Not just correlation between sales and discounted days, lets check what the traffic levels are too.

This project digs past the naive comparison to answer: **what is the true causal effect of applying a discount on sales?**

## Key Questions Explored

1. **Do discount days have higher sales?** Yes, but the raw comparison is misleading.
2. **Are discount days also higher-traffic days?** Yes. Discounted days have like 400+ more traffic on average, so we're comparing high traffic days WITH discounts and low traffic days WITHOUT discounts. This is not a fair comparison at all.
3. **What are the actual confounders?** Traffic, holidays, and weekends all correlate with both discount assignment and sales.
4. **What is the true discount effect after controlling for confounders?**

## Dataset

Daily e-commerce data with the following features:

| Column | Description |
|---|---|
| `date` | Date of observation |
| `sales` | Daily units sold |
| `traffic` | Daily number of visitors |
| `is_discount_day` | Binary flag: 1 if a discount was applied |
| `holiday` | Binary flag: 1 if a public holiday |
| `is_weekend` | Binary flag: 1 if Saturday or Sunday |
| `day_of_week` | Day of week (numeric) |

No missing values in the dataset.

## Methodology

### 1. Exploratory Data Analysis (EDA)

- Compared average sales and traffic on discount vs non-discount days
- Examined distributions using histograms and box plots, split by discount status
- Identified statistical outliers using the IQR method
- Visualised the traffic vs sales relationship with a scatter plot by discount status (notice how the overlaps are almost non-existent)

### 2. Correlation Analysis

A correlation matrix was computed to find our confounders, variables that affect both discount assignment and sales:

| Variable | Correlation with Sales | Correlation with Discount |
|---|---|---|
| Traffic | 0.715 | 0.806 |
| Holiday | 0.560 | 0.577 |
| Is Weekend | 0.419 | 0.551 |
| Day of Week | 0.319 | 0.421 |

**Finding:** Traffic is the strongest confounder (r = 0.806 with discount assignment), meaning discounts tend to be applied on days that already have higher traffic.

### 3. Causal DAG

A Directed Acyclic Graph (DAG) was built to model the causal structure:

```
Traffic ──────────────────────────────► Sales
   │                                      ▲
Holiday ──► Discount ────────────────────┤
   │                                      │
Weekend ──────────────────────────────────┘
```

To isolate the causal effect of **Discount -> Sales**, we need to block all backdoor paths by controlling for Traffic, Holiday, and Weekend. Which is in line with our EDA analysis stating Traffic, Holiday and Weekends are confounders.

### 4. Regression Modeling

An OLS regression model was fitted to estimate the discount effect while controlling for confounders:

```
Sales = β₀ + β₁(is_discount_day) + β₂(traffic) + β₃(holiday) + β₄(is_weekend) + ε
```

This controls for all the confounders identified in the DAG and gives a cleaner estimate of the actual causal effect of discounting.

## Key Findings

- **The naive comparison overstates the discount effect.** The higher sales on discount days might just be because more people showed up that day.
- **Traffic is the primary confounder**, with the highest correlation to both discount assignment and sales.
- **Holidays and weekends** are additional confounders that inflate the naive discount vs sales correlation.
- **After controlling for confounders**, the regression isolates the true incremental effect of discounting on sales.

## Project Structure

```
├── notebooks/
│   └── 00_discount_analysis.ipynb   # Main analysis notebook
├── data/                            # Dataset (not tracked)
└── README.md
```

## Requirements

- Python 3.x
- pandas
- numpy
- matplotlib
- statsmodels
- networkx (for DAG visualisation)

Install dependencies:

```bash
pip install pandas numpy matplotlib statsmodels networkx
```

## Usage

Open and run the Jupyter notebook end-to-end:

```bash
jupyter notebook notebooks/00_discount_analysis.ipynb
```

## Concepts Used

- Exploratory Data Analysis (EDA)
- Correlation analysis and confounder identification
- Causal Directed Acyclic Graphs (DAGs)
- Backdoor criterion for causal identification
- Ordinary Least Squares (OLS) regression for causal effect estimation

## Author

[Miracle Bassey](https://github.com/Miracle-Bassey)
