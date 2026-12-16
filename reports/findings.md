# Supermarket Profitability, Q1 2019: Findings Report

**Prepared by:** Victor Adrian · **Tools:** Excel (pivot tables, dashboard), Python (pandas) · **Data:** Kaggle *Supermarket Sales*, 1,000 transactions, 1 Jan – 30 Mar 2019

## 1. Executive summary

The chain sold $322,967 (including 5% tax) and booked $15,379 in gross income over the quarter. Gross income is a fixed 4.76% of every sale in this dataset, so every "profitability" comparison is really a comparison of sales volume. On that basis the three branches, both customer types and both genders are close to even. The clearest differences are by day: Saturday and Tuesday are strongest and Monday is weakest, mostly because of the number of customers.

## 2. Scope and method

- Excel: text dates converted to dates, `Week day` column added, pivot tables and a dashboard built on the Worked Data sheet.
- Python: `scripts/analysis.py` recomputes each figure and writes `reports/metrics.json`.

## 3. Findings

### 3.1 Totals

| Metric | Value |
|---|---:|
| Sales incl. tax | $322,966.75 |
| Cost of goods sold | $307,587.38 |
| Gross income | $15,379.37 |
| Gross margin (every row) | 4.76% |
| Average basket | $322.97 |
| Average rating | 6.97 |

### 3.2 Gross income by segment

| Segment | Group | Gross income | Share |
|---|---|---:|---:|
| Branch | C (Naypyitaw) | $5,265 | 34.2% |
| | A (Yangon) | $5,057 | 32.9% |
| | B (Mandalay) | $5,057 | 32.9% |
| Customer type | Member | $7,820 | 50.8% |
| | Normal | $7,559 | 49.2% |
| Gender | Female | $7,994 | 52.0% |
| | Male | $7,385 | 48.0% |
| Payment | Cash / Ewallet / Credit card | $5,343 / $5,238 / $4,798 | |
| Month | Jan / Feb / Mar | $5,538 / $4,629 / $5,212 | |

### 3.3 Product lines

Food & beverages $2,674 · Sports & travel $2,625 · Electronic accessories $2,588 · Fashion accessories $2,586 · Home & lifestyle $2,565 · Health & beauty $2,343.

### 3.4 Day of week

| Day | Transactions | Gross income |
|---|---:|---:|
| Mon | 125 | $1,805 |
| Tue | 158 | $2,452 |
| Wed | 143 | $2,082 |
| Thu | 138 | $2,159 |
| Fri | 139 | $2,092 |
| Sat | 164 | $2,672 |
| Sun | 133 | $2,117 |

### 3.5 Rating

Correlation between rating and gross income per sale: r = −0.04 (no relationship).

## 4. Recommendations

| # | Action | Why | Measure of success |
|---|---|---|---|
| 1 | Run a Monday promotion | Lowest transactions and income | Monday transactions vs. Q1 baseline (125) |
| 2 | Align staff and stock with Saturday and Tuesday | Highest footfall | Queue time and stock-outs on peak days |
| 3 | Launch a member offer | Members spend slightly more per basket | Member share of transactions |
| 4 | Share one branch playbook | Branches differ by only 4% | Spread between branches stays low |
| 5 | Capture product-level costs | Margin is fixed at 4.76% in this data | Real margin by product line |

## 5. Limitations and corrections

- **"Gross income" equals the 5% tax column** in this dataset, so it is a fixed share of sales, not true profit. Gross margin by product line is identical (4.76%) for that reason.
- Three months, three branches and 1,000 rows: differences of a few percent are within normal variation.
- **Data fix:** invoice 315-22-5665 has product line "Work" in the Worked Data sheet but "Home and lifestyle" in the Original Data sheet. The analysis script corrects it; the workbook's product-line pivot should be refreshed after fixing that cell.
- Membership share is 50.8% (previously reported as 51%).
